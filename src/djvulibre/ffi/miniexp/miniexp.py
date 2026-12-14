"""The core miniexp data type."""
# ruff: file-ignore[non-camel-case-class-name]
# mypy: disable-error-code=empty-body

from enum import IntEnum
from typing import Self

from djvulibre.ffi.ctypes_helpers import CtypesOpaquePointer


class miniexp_t(CtypesOpaquePointer):
    """An opaque pointer to a miniexp."""


class MiniExpInternalKind(IntEnum):
    """Python-only enum with internal DjVuLibre codes of miniexp expressions."""
    LIST = 0
    OBJECT = 1
    SYMBOL = 2
    NUMBER = 3

    @classmethod
    def from_miniexp(cls, p: miniexp_t) -> Self:
        return cls(p.address & 3)
