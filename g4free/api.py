"""REST API G4FREE berbasis FastAPI untuk layanan percakapan AI."""

from __future__ import annotations

import asyncio
import logging
import os
import secrets
import time
import uuid
from contextlib import asynccontextmanager
from typing import AsyncIterator, Literal, Optional

import uvicorn
from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException, Request, Security, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from g4f.client import AsyncClient
from pydantic import BaseModel, Field, field_validator, model_validator

load_dotenv()

logger = logging.getLogger(__name__)

APP_NAME = "G4FREE"
APP_VERSION = "1.0.0"

DEFAULT_MODEL = os.getenv("G4F_MODEL", "gpt-4o-mini").strip() or "gpt-4o-mini"
API_KEY = os.getenv("G4FREE_API_KEY", "").strip()
HOST = os.getenv("G4FREE_HOST", "127.0.0.1")
PORT = int(os.getenv("G4FREE_PORT", os.getenv("PORT", "8000")))
REQUEST_TIMEOUT = float(os.getenv("G4FREE_TIMEOUT", "60"))
MAX_CONCURRENT_REQUESTS = int(os.getenv("G4FREE_MAX_CONCURRENT_REQUESTS", "10"))
MAX_MESSAGE_LENGTH = 32_000
MAX_MESSAGES = 100
MAX_CONTEXT_LENGTH = 100_000

if REQUEST_TIMEOUT <= 0:
    raise ValueError("G4FREE_TIMEOUT harus lebih besar dari nol.")

if MAX_CONCURRENT_REQUESTS < 1:
    raise ValueError("G4FREE_MAX_CONCURRENT_REQUESTS minimal 1.")

if not 1 <= PORT <= 65535:
    raise ValueError("Port harus berada dalam rentang 1 sampai 65535.")

CORS_ORIGINS = [
    origin.strip()
    for origin in os.getenv("G4FREE_CORS_ORIGINS", "").split(",")
    if origin.strip()
]

bearer_scheme = HTTPBearer(auto_error=False)


class ChatMessage(BaseModel):
    """Pesan percakapan yang dikirim ke model AI."""

    role: Literal["system", "user", "assistant"]
    content: str = Field(min_length=1, max_length=MAX_MESSAGE_LENGTH)

    @field_validator("content")
    @classmethod
    def validate_content(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Isi pesan tidak boleh kosong.")
        return value


class ChatRequest(BaseModel):
    """Permintaan percakapan sederhana."""

    message: str = Field(min_length=1, max_length=MAX_MESSAGE_LENGTH)
    model: str = Field(default=DEFAULT_MODEL, min_length=1, max_length=128)
    system_prompt: Optional[str] = Field(
        default=None,
        max_length=MAX_MESSAGE_LENGTH,
    )
    history: list[ChatMessage] = Field(
        default_factory=list,
        max_length=MAX_MESSAGES - 1,
    )

    @field_validator("message", "model")
    @classmethod
    def validate_non_empty(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Nilai tidak boleh kosong.")
        return value

    @model_validator(mode="after")
    def validate_context(self) -> ChatRequest:
        total_length = (
            len(self.message)
            + len(self.system_prompt or "")
            + sum(len(message.content) for message in self.history)
        )

        if total_length > MAX_CONTEXT_LENGTH:
            raise ValueError(
                f"Total panjang percakapan maksimal {MAX_CONTEXT_LENGTH} karakter."
            )

        if self.system_prompt and len(self.history) + 2 > MAX_MESSAGES:
            raise ValueError(f"Jumlah pesan maksimal {MAX_MESSAGES}.")

        return self


class ChatResponse(BaseModel):
    """Respons percakapan sederhana."""

    model: str
    response: str


class ChatCompletionRequest(BaseModel):
    """Permintaan chat completion dengan format kompatibel OpenAI."""

    model: str = Field(default=DEFAULT_MODEL, min_length=1, max_length=128)
    messages: list[ChatMessage] = Field(
        min_length=1,
        max_length=MAX_MESSAGES,
    )
    temperature: Optional[float] = Field(default=None, ge=0.0, le=2.0)
    top_p: Optional[float] = Field(default=None, ge=0.0, le=1.0)
    max_tokens: Optional[int] = Field(default=None, ge=1, le=32_768)
    stream: bool = False

    @field_validator("model")
    @classmethod
    def validate_model(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Nama model tidak boleh kosong.")
        return value

    @model_validator(mode="after")
    def validate_messages(self) -> ChatCompletionRequest:
        total_length = sum(len(message.content) for message in self.messages)

        if total_length > MAX_CONTEXT_LENGTH:
            raise ValueError(
                f"Total panjang percakapan maksimal {MAX_CONTEXT_LENGTH} karakter."
            )

        return self


class AssistantMessage(BaseModel):
    """Pesan jawaban dari asisten AI."""

    role: Literal["assistant"] = "assistant"
    content: str


class ChatCompletionChoice(BaseModel):
    """Pilihan hasil chat completion."""

    index: int = 0
    message: AssistantMessage
    finish_reason: str = "stop"


class ChatCompletionResponse(BaseModel):
    """Respons chat completion dengan format kompatibel OpenAI."""

    id: str
    object: Literal["chat.completion"] = "chat.completion"
    created: int
    model: str
    choices: list[ChatCompletionChoice]


class HealthResponse(BaseModel):
    """Status layanan API."""

    status: str
    service: str
    version: str


@asynccontextmanager
async def lifespan(application: FastAPI) -> AsyncIterator[None]:
    """Inisialisasi sumber daya selama aplikasi berjalan."""

    application.state.client = AsyncClient()
    application.state.request_semaphore = asyncio.Semaphore(
        MAX_CONCURRENT_REQUESTS
    )

    logger.info("%s versi %s berhasil dijalankan.", APP_NAME, APP_VERSION)

    if not API_KEY:
        logger.warning(
            "G4FREE_API_KEY belum dikonfigurasi. "
            "Endpoint percakapan dapat diakses tanpa autentikasi."
        )

    try:
        yield
    finally:
        client = application.state.client
        close = getattr(client, "aclose", None)

        if callable(close):
            await close()

        logger.info("Layanan %s dihentikan.", APP_NAME)


app = FastAPI(
    title=APP_NAME,
    description=(
        "API percakapan AI berbasis g4f dengan dukungan riwayat percakapan "
        "dan endpoint chat completion kompatibel OpenAI."
    ),
    version=APP_VERSION,
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

if CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=CORS_ORIGINS,
        allow_credentials=False,
        allow_methods=["GET", "POST", "OPTIONS"],
        allow_headers=["Authorization", "Content-Type"],
    )


async def verify_api_key(
    credentials: Optional[HTTPAuthorizationCredentials] = Security(
        bearer_scheme
    ),
) -> None:
    """Validasi Bearer token apabila API key telah dikonfigurasi."""

    if not API_KEY:
        return

    if (
        credentials is None
        or credentials.scheme.lower() != "bearer"
        or not secrets.compare_digest(
            credentials.credentials.encode("utf-8"),
            API_KEY.encode("utf-8"),
        )
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="API key tidak valid atau tidak diberikan.",
            headers={"WWW-Authenticate": "Bearer"},
        )


async def generate_completion(
    request: Request,
    payload: ChatCompletionRequest,
) -> ChatCompletionResponse:
    """Kirim permintaan ke g4f dan normalisasi hasil percakapan."""

    if payload.stream:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Streaming belum didukung. Gunakan stream=false.",
        )

    client: AsyncClient = request.app.state.client
    semaphore: asyncio.Semaphore = request.app.state.request_semaphore

    options = {
        key: value
        for key, value in {
            "temperature": payload.temperature,
            "top_p": payload.top_p,
            "max_tokens": payload.max_tokens,
        }.items()
        if value is not None
    }

    messages = [message.model_dump() for message in payload.messages]

    async def execute_request():
        async with semaphore:
            return await client.chat.completions.create(
                model=payload.model,
                messages=messages,
                stream=False,
                **options,
            )

    try:
        result = await asyncio.wait_for(
            execute_request(),
            timeout=REQUEST_TIMEOUT,
        )
    except asyncio.TimeoutError as exc:
        logger.warning("Permintaan ke penyedia AI melewati batas waktu.")
        raise HTTPException(
            status_code=status.HTTP_504_GATEWAY_TIMEOUT,
            detail="Penyedia AI tidak merespons dalam batas waktu.",
        ) from exc
    except Exception as exc:
        logger.error(
            "Permintaan ke penyedia AI gagal: %s",
            type(exc).__name__,
        )
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Gagal mendapatkan respons dari penyedia AI.",
        ) from exc

    choices = getattr(result, "choices", None)

    if not choices:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Penyedia AI tidak mengembalikan jawaban.",
        )

    choice = choices[0]
    message = getattr(choice, "message", None)
    content = getattr(message, "content", None)

    if not isinstance(content, str) or not content.strip():
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Penyedia AI mengembalikan respons kosong atau tidak valid.",
        )

    finish_reason = getattr(choice, "finish_reason", None) or "stop"

    return ChatCompletionResponse(
        id=f"chatcmpl-{uuid.uuid4().hex}",
        created=int(time.time()),
        model=payload.model,
        choices=[
            ChatCompletionChoice(
                index=0,
                message=AssistantMessage(content=content),
                finish_reason=str(finish_reason),
            )
        ],
    )


@app.get("/", tags=["Informasi"])
async def root() -> dict[str, str]:
    """Tampilkan informasi dasar layanan G4FREE."""

    return {
        "name": APP_NAME,
        "version": APP_VERSION,
        "status": "running",
        "description": "Layanan API percakapan AI berbasis g4f.",
        "documentation": "/docs",
        "health": "/health",
        "chat": "/chat",
        "chat_completions": "/v1/chat/completions",
    }


@app.get(
    "/health",
    response_model=HealthResponse,
    tags=["Informasi"],
)
async def health_check() -> HealthResponse:
    """Periksa status aplikasi tanpa menghubungi penyedia AI."""

    return HealthResponse(
        status="ok",
        service=APP_NAME,
        version=APP_VERSION,
    )


@app.post(
    "/chat",
    response_model=ChatResponse,
    dependencies=[Depends(verify_api_key)],
    tags=["Percakapan"],
)
async def chat(
    payload: ChatRequest,
    request: Request,
) -> ChatResponse:
    """Kirim pesan dengan dukungan system prompt dan riwayat percakapan."""

    messages: list[ChatMessage] = []

    if payload.system_prompt and payload.system_prompt.strip():
        messages.append(
            ChatMessage(
                role="system",
                content=payload.system_prompt,
            )
        )

    messages.extend(payload.history)
    messages.append(
        ChatMessage(
            role="user",
            content=payload.message,
        )
    )

    completion = await generate_completion(
        request,
        ChatCompletionRequest(
            model=payload.model.strip(),
            messages=messages,
        ),
    )

    return ChatResponse(
        model=completion.model,
        response=completion.choices[0].message.content,
    )


@app.post(
    "/v1/chat/completions",
    response_model=ChatCompletionResponse,
    dependencies=[Depends(verify_api_key)],
    tags=["OpenAI Compatible"],
)
async def chat_completions(
    payload: ChatCompletionRequest,
    request: Request,
) -> ChatCompletionResponse:
    """Buat chat completion non-streaming dengan format kompatibel OpenAI."""

    return await generate_completion(request, payload)


def run_api(
    host: str = HOST,
    port: int = PORT,
    reload: bool = False,
) -> None:
    """Jalankan server API menggunakan Uvicorn."""

    uvicorn.run(
        "g4free.api:app",
        host=host,
        port=port,
        reload=reload,
        log_level=os.getenv("G4FREE_LOG_LEVEL", "info").lower(),
    )


if __name__ == "__main__":
    run_api()