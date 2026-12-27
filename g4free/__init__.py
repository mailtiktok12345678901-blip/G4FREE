"""G4FREE — Integrasi model AI, chatbot, dan API percakapan berbasis g4f."""

from importlib import import_module
from types import ModuleType
from typing import TYPE_CHECKING

__version__ = "1.0.0"
__author__ = "mailtiktok12345678901-blip"

__all__ = [
    "__version__",
    "client",
    "api",
]

if TYPE_CHECKING:
    from . import api, client


def __getattr__(name: str) -> ModuleType:
    """Muat submodul saat pertama kali diakses."""
    if name in {"client", "api"}:
        module = import_module(f".{name}", __name__)
        globals()[name] = module
        return module

    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


def __dir__() -> list[str]:
    """Tampilkan atribut paket dan submodul yang tersedia."""
    return sorted(set(globals()) | set(__all__))