"""Klien G4FREE untuk mengakses model AI melalui pustaka g4f."""

from __future__ import annotations

import os
from collections.abc import Iterator, Mapping, Sequence
from typing import Any, Optional, Union

from g4f.client import Client

__all__ = [
    "DEFAULT_MODEL",
    "G4FreeClient",
    "G4FreeError",
    "chat",
    "stream_chat",
]

DEFAULT_MODEL = "gpt-4o-mini"

Message = Mapping[str, str]
ChatInput = Union[str, Sequence[Message]]

_VALID_ROLES = frozenset({"system", "user", "assistant"})


class G4FreeError(RuntimeError):
    """Kesalahan saat mengakses layanan AI atau memproses respons."""


def _validate_text(value: str, field: str) -> str:
    """Memastikan nilai berupa teks yang tidak kosong."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} harus berupa teks yang tidak kosong.")
    return value


def _prepare_messages(
    messages: ChatInput,
    system_prompt: Optional[str] = None,
) -> list[dict[str, str]]:
    """Memvalidasi dan menyalin pesan tanpa mengubah data pemanggil."""
    prepared: list[dict[str, str]] = []

    if system_prompt is not None:
        prepared.append(
            {
                "role": "system",
                "content": _validate_text(system_prompt, "System prompt"),
            }
        )

    if isinstance(messages, str):
        prepared.append(
            {
                "role": "user",
                "content": _validate_text(messages, "Pesan"),
            }
        )
        return prepared

    if not isinstance(messages, Sequence) or not messages:
        raise ValueError("Daftar pesan tidak boleh kosong.")

    for index, message in enumerate(messages):
        if not isinstance(message, Mapping):
            raise ValueError(f"Pesan pada indeks {index} harus berupa objek.")

        role = message.get("role")
        content = message.get("content")

        if not isinstance(role, str) or role not in _VALID_ROLES:
            raise ValueError(
                f"Role pesan pada indeks {index} harus berupa "
                "'system', 'user', atau 'assistant'."
            )

        if not isinstance(content, str) or not content.strip():
            raise ValueError(
                f"Content pesan pada indeks {index} harus berupa "
                "teks yang tidak kosong."
            )

        prepared.append({"role": role, "content": content})

    return prepared


class G4FreeClient:
    """Klien percakapan G4FREE dengan dukungan respons biasa dan streaming.

    Model dapat ditentukan melalui parameter ``model`` atau variabel
    lingkungan ``G4F_MODEL``. Jika keduanya tidak tersedia, klien
    menggunakan ``DEFAULT_MODEL``.

    Riwayat percakapan dikelola oleh pemanggil sehingga setiap permintaan
    dapat digunakan secara independen.
    """

    def __init__(
        self,
        model: Optional[str] = None,
        *,
        system_prompt: Optional[str] = None,
        provider: Optional[Any] = None,
        client: Optional[Client] = None,
    ) -> None:
        """Menginisialisasi klien dan konfigurasi default percakapan."""
        if client is not None and provider is not None:
            raise ValueError(
                "Parameter client dan provider tidak dapat digunakan bersamaan."
            )

        if model is None:
            model = os.getenv("G4F_MODEL") or DEFAULT_MODEL

        self.model = _validate_text(model, "Model").strip()
        self.system_prompt = (
            _validate_text(system_prompt, "System prompt")
            if system_prompt is not None
            else None
        )

        if client is not None:
            self._client = client
        elif provider is not None:
            self._client = Client(provider=provider)
        else:
            self._client = Client()

    def _build_request(
        self,
        messages: ChatInput,
        model: Optional[str],
        system_prompt: Optional[str],
        stream: bool,
        options: dict[str, Any],
    ) -> dict[str, Any]:
        """Membangun parameter permintaan yang kompatibel dengan g4f."""
        if "stream" in options:
            raise ValueError(
                "Gunakan chat() untuk respons biasa atau "
                "stream_chat() untuk respons streaming."
            )

        selected_model = (
            self.model
            if model is None
            else _validate_text(model, "Model").strip()
        )

        selected_prompt = (
            self.system_prompt if system_prompt is None else system_prompt
        )

        return {
            **options,
            "model": selected_model,
            "messages": _prepare_messages(messages, selected_prompt),
            "stream": stream,
        }

    def chat(
        self,
        messages: ChatInput,
        *,
        model: Optional[str] = None,
        system_prompt: Optional[str] = None,
        **kwargs: Any,
    ) -> str:
        """Mengirim pesan dan mengembalikan teks respons lengkap.

        ``messages`` dapat berupa teks tunggal atau daftar pesan dengan
        atribut ``role`` dan ``content``. Parameter tambahan diteruskan
        ke ``g4f.client.Client.chat.completions.create``.
        """
        request = self._build_request(
            messages=messages,
            model=model,
            system_prompt=system_prompt,
            stream=False,
            options=kwargs,
        )

        try:
            response = self._client.chat.completions.create(**request)
            choices = getattr(response, "choices", None)

            if not choices:
                raise G4FreeError("Model AI tidak mengembalikan pilihan respons.")

            message = getattr(choices[0], "message", None)
            content = getattr(message, "content", None)

            if not isinstance(content, str) or not content.strip():
                raise G4FreeError("Model AI mengembalikan respons kosong.")

            return content

        except G4FreeError:
            raise
        except Exception as exc:
            raise G4FreeError(
                "Gagal memperoleh respons dari layanan AI."
            ) from exc

    def stream_chat(
        self,
        messages: ChatInput,
        *,
        model: Optional[str] = None,
        system_prompt: Optional[str] = None,
        **kwargs: Any,
    ) -> Iterator[str]:
        """Mengirim pesan dan menghasilkan potongan teks secara bertahap.

        Potongan teks dikembalikan tanpa menghapus spasi atau baris baru
        agar format respons asli tetap terjaga.
        """
        request = self._build_request(
            messages=messages,
            model=model,
            system_prompt=system_prompt,
            stream=True,
            options=kwargs,
        )

        response = None
        received_content = False

        try:
            response = self._client.chat.completions.create(**request)

            for chunk in response:
                choices = getattr(chunk, "choices", None)
                if not choices:
                    continue

                delta = getattr(choices[0], "delta", None)
                content = getattr(delta, "content", None)

                if content is None or content == "":
                    continue

                if not isinstance(content, str):
                    raise G4FreeError(
                        "Format potongan respons AI tidak valid."
                    )

                if content.strip():
                    received_content = True

                yield content

            if not received_content:
                raise G4FreeError("Model AI mengembalikan respons kosong.")

        except G4FreeError:
            raise
        except Exception as exc:
            raise G4FreeError(
                "Gagal menerima respons streaming dari layanan AI."
            ) from exc
        finally:
            close = getattr(response, "close", None)
            if callable(close):
                close()


def chat(
    messages: ChatInput,
    *,
    model: Optional[str] = None,
    system_prompt: Optional[str] = None,
    **kwargs: Any,
) -> str:
    """Mengirim pesan tanpa perlu membuat instance G4FreeClient."""
    client = G4FreeClient(model=model, system_prompt=system_prompt)
    return client.chat(messages, **kwargs)


def stream_chat(
    messages: ChatInput,
    *,
    model: Optional[str] = None,
    system_prompt: Optional[str] = None,
    **kwargs: Any,
) -> Iterator[str]:
    """Menghasilkan respons streaming tanpa membuat klien secara manual."""
    client = G4FreeClient(model=model, system_prompt=system_prompt)
    yield from client.stream_chat(messages, **kwargs)