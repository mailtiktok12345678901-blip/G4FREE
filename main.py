"""G4FREE - Chatbot AI dan layanan API berbasis g4f.

Penggunaan:
    python main.py
    python main.py --chat
    python main.py --prompt "Apa itu kecerdasan buatan?"
    python main.py --model gpt-4o-mini
    python main.py --api
    python main.py --api --host 127.0.0.1 --port 8000
    python main.py --help
"""

from __future__ import annotations

import argparse
import logging
import os
import sys
from pathlib import Path
from typing import Optional, Sequence

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
APP_NAME = "G4FREE"
DEFAULT_MODEL = "gpt-4o-mini"
DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 8000
DEFAULT_MAX_HISTORY = 20

logger = logging.getLogger(APP_NAME)


def load_environment() -> None:
    """Memuat konfigurasi dari file .env tanpa menimpa variabel sistem."""
    load_dotenv(dotenv_path=BASE_DIR / ".env", override=False)


def configure_logging(debug: bool = False) -> None:
    """Mengatur format dan tingkat pencatatan aplikasi."""
    logging.basicConfig(
        level=logging.DEBUG if debug else logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    if not debug:
        for name in ("httpx", "httpcore", "urllib3", "g4f"):
            logging.getLogger(name).setLevel(logging.WARNING)


def positive_integer(value: str) -> int:
    """Memvalidasi bilangan bulat positif."""
    try:
        number = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            "Nilai harus berupa bilangan bulat."
        ) from exc

    if number < 1:
        raise argparse.ArgumentTypeError("Nilai harus lebih besar dari nol.")

    return number


def valid_port(value: str) -> int:
    """Memvalidasi nomor port server."""
    port = positive_integer(value)

    if port > 65535:
        raise argparse.ArgumentTypeError(
            "Port harus berada dalam rentang 1 hingga 65535."
        )

    return port


def parse_arguments(
    argv: Optional[Sequence[str]] = None,
) -> argparse.Namespace:
    """Membaca argumen dari command line."""
    parser = argparse.ArgumentParser(
        prog="main.py",
        description="G4FREE - Chatbot AI dan layanan API berbasis g4f.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )

    mode = parser.add_mutually_exclusive_group()

    mode.add_argument(
        "--chat",
        action="store_true",
        help="Menjalankan chatbot interaktif (mode bawaan).",
    )

    mode.add_argument(
        "--api",
        action="store_true",
        help="Menjalankan server REST API.",
    )

    mode.add_argument(
        "-p",
        "--prompt",
        type=str,
        metavar="TEKS",
        help="Mengirim satu pertanyaan dan menampilkan jawabannya.",
    )

    parser.add_argument(
        "-m",
        "--model",
        default=(
            os.getenv("G4F_MODEL")
            or os.getenv("DEFAULT_MODEL")
            or DEFAULT_MODEL
        ),
        help="Nama model AI yang digunakan.",
    )

    parser.add_argument(
        "--system",
        default=os.getenv("SYSTEM_PROMPT", ""),
        metavar="TEKS",
        help="Instruksi sistem untuk percakapan CLI.",
    )

    parser.add_argument(
        "--max-history",
        type=positive_integer,
        default=os.getenv("MAX_HISTORY", str(DEFAULT_MAX_HISTORY)),
        help="Jumlah maksimum pasangan pesan dalam riwayat percakapan.",
    )

    parser.add_argument(
        "--host",
        default=os.getenv("HOST") or DEFAULT_HOST,
        help="Alamat host server API.",
    )

    parser.add_argument(
        "--port",
        type=valid_port,
        default=os.getenv("PORT", str(DEFAULT_PORT)),
        help="Nomor port server API.",
    )

    parser.add_argument(
        "--reload",
        action="store_true",
        help="Memuat ulang server saat kode berubah (untuk pengembangan).",
    )

    parser.add_argument(
        "--debug",
        action="store_true",
        help="Mengaktifkan pencatatan debug.",
    )

    args = parser.parse_args(argv)

    args.model = args.model.strip()
    args.host = args.host.strip()
    args.system = args.system.strip()

    if not args.model:
        parser.error("Nama model tidak boleh kosong.")

    if not args.host:
        parser.error("Alamat host tidak boleh kosong.")

    if args.prompt is not None:
        args.prompt = args.prompt.strip()

        if not args.prompt:
            parser.error("Pertanyaan tidak boleh kosong.")

    if args.reload and not args.api:
        parser.error("--reload hanya dapat digunakan bersama --api.")

    return args


class ChatSession:
    """Mengelola percakapan dan riwayat pesan dengan g4f."""

    def __init__(
        self,
        model: str,
        system_prompt: str = "",
        max_history: int = DEFAULT_MAX_HISTORY,
    ) -> None:
        from g4f.client import Client

        self.client = Client()
        self.model = model
        self.system_prompt = system_prompt
        self.max_history = max_history
        self.history: list[dict[str, str]] = []

    def clear(self) -> None:
        """Menghapus riwayat tanpa mengubah instruksi sistem."""
        self.history.clear()

    def ask(self, prompt: str) -> str:
        """Mengirim pesan dan menyimpan percakapan jika berhasil."""
        prompt = prompt.strip()

        if not prompt:
            raise ValueError("Pesan tidak boleh kosong.")

        messages: list[dict[str, str]] = []

        if self.system_prompt:
            messages.append(
                {
                    "role": "system",
                    "content": self.system_prompt,
                }
            )

        messages.extend(message.copy() for message in self.history)

        user_message = {
            "role": "user",
            "content": prompt,
        }
        messages.append(user_message)

        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            stream=False,
        )

        if not response or not response.choices:
            raise RuntimeError("Penyedia AI tidak mengembalikan jawaban.")

        content = response.choices[0].message.content

        if not isinstance(content, str) or not content.strip():
            raise RuntimeError("Penyedia AI mengembalikan jawaban kosong.")

        answer = content.strip()

        self.history.extend(
            [
                user_message,
                {
                    "role": "assistant",
                    "content": answer,
                },
            ]
        )

        max_messages = self.max_history * 2

        if len(self.history) > max_messages:
            self.history = self.history[-max_messages:]

        return answer


def print_banner(model: str) -> None:
    """Menampilkan informasi awal chatbot."""
    print(
        "\n"
        "==================================================\n"
        "                    G4FREE                        \n"
        "          Chatbot AI berbasis Python & g4f        \n"
        "=================================================="
    )
    print(f"Model aktif : {model}")
    print("Ketik /help untuk melihat daftar perintah.")
    print("Ketik /exit untuk keluar.")
    print("Jangan kirim data pribadi atau informasi rahasia.")
    print("--------------------------------------------------")


def print_chat_help() -> None:
    """Menampilkan perintah yang tersedia dalam mode interaktif."""
    print(
        "\nDaftar perintah:\n"
        "  /help          Menampilkan bantuan.\n"
        "  /clear         Menghapus riwayat percakapan.\n"
        "  /model         Menampilkan model aktif.\n"
        "  /model NAMA    Mengganti model dan menghapus riwayat.\n"
        "  /history       Menampilkan riwayat percakapan.\n"
        "  /exit          Keluar dari chatbot.\n"
        "  /quit          Keluar dari chatbot.\n"
    )


def print_history(session: ChatSession) -> None:
    """Menampilkan riwayat percakapan yang tersimpan di memori."""
    if not session.history:
        print("Riwayat percakapan masih kosong.")
        return

    print("\n--- Riwayat Percakapan ---")

    for message in session.history:
        role = "Anda" if message["role"] == "user" else APP_NAME
        print(f"\n{role}: {message['content']}")

    print("\n--------------------------")


def run_chat(session: ChatSession) -> int:
    """Menjalankan chatbot interaktif melalui terminal."""
    print_banner(session.model)

    while True:
        try:
            prompt = input("\nAnda: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nTerima kasih telah menggunakan G4FREE!")
            return 0

        if not prompt:
            continue

        parts = prompt.split(maxsplit=1)
        command = parts[0].lower()

        if command in {"/exit", "/quit"}:
            print("Terima kasih telah menggunakan G4FREE!")
            return 0

        if command == "/help":
            print_chat_help()
            continue

        if command == "/clear":
            session.clear()
            print("Riwayat percakapan berhasil dihapus.")
            continue

        if command == "/history":
            print_history(session)
            continue

        if command == "/model":
            if len(parts) == 1:
                print(f"Model aktif: {session.model}")
            else:
                new_model = parts[1].strip()

                if new_model != session.model:
                    session.model = new_model
                    session.clear()
                    print(f"Model diganti menjadi: {session.model}")
                    print("Riwayat percakapan telah dihapus.")
                else:
                    print(f"Model {session.model} sudah aktif.")

            continue

        try:
            answer = session.ask(prompt)
            print(f"\n{APP_NAME}: {answer}")

        except KeyboardInterrupt:
            print("\nPermintaan dibatalkan.")

        except Exception as exc:
            logger.error(
                "Gagal mendapatkan jawaban: %s",
                exc,
                exc_info=logger.isEnabledFor(logging.DEBUG),
            )
            print(
                "Silakan periksa koneksi internet atau coba model lain "
                "dengan perintah /model NAMA."
            )


def run_api(
    host: str,
    port: int,
    model: str,
    reload: bool = False,
    debug: bool = False,
) -> int:
    """Menjalankan aplikasi ASGI dari modul g4free.api."""
    import uvicorn

    os.environ["G4F_MODEL"] = model
    os.environ["DEFAULT_MODEL"] = model

    logger.info("Menjalankan server API %s.", APP_NAME)
    logger.info("Host: %s | Port: %d | Model: %s", host, port, model)

    if host in {"0.0.0.0", "::"}:
        logger.warning(
            "Server mendengarkan semua antarmuka jaringan. "
            "Pastikan akses API dilindungi sebelum digunakan secara publik."
        )

    uvicorn.run(
        "g4free.api:app",
        host=host,
        port=port,
        reload=reload,
        reload_dirs=[str(BASE_DIR)] if reload else None,
        log_level="debug" if debug else "info",
    )

    return 0


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Titik masuk utama aplikasi G4FREE."""
    load_environment()
    args = parse_arguments(argv)
    configure_logging(args.debug)

    try:
        if args.api:
            return run_api(
                host=args.host,
                port=args.port,
                model=args.model,
                reload=args.reload,
                debug=args.debug,
            )

        session = ChatSession(
            model=args.model,
            system_prompt=args.system,
            max_history=args.max_history,
        )

        if args.prompt is not None:
            print(session.ask(args.prompt))
            return 0

        return run_chat(session)

    except KeyboardInterrupt:
        print("\nG4FREE dihentikan.", file=sys.stderr)
        return 130

    except ImportError as exc:
        logger.error(
            "Gagal memuat modul: %s. "
            "Pastikan dependensi terpasang dengan menjalankan "
            "'python -m pip install -r requirements.txt'.",
            exc,
            exc_info=args.debug,
        )
        return 1

    except Exception as exc:
        logger.error(
            "Terjadi kesalahan saat menjalankan G4FREE: %s",
            exc,
            exc_info=args.debug,
        )
        return 1


if __name__ == "__main__":
    raise SystemExit(main())