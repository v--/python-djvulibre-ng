"""The core miniexp data type."""
# ruff: file-ignore[non-camel-case-class-name]
# mypy: disable-error-code=empty-body

from enum import IntEnum
from typing import Self

from djvulibre.ffi.ctypes_helpers import CtypesOpaquePointer


class miniexp_p(CtypesOpaquePointer):
    """An opaque pointer to a miniexp.

    The C API calls this pointer a `minivar_t`, however this usage is inconsistent with structures and classes
    who are also exposed with a `_t` suffix.

    So we use the ctypes-compliant name `miniexp_p`.
    """


class MiniExpInternalKind(IntEnum):
    """Python-only enum with internal DjVuLibre codes of miniexp expressions."""
    LIST = 0
    OBJECT = 1
    SYMBOL = 2
    NUMBER = 3

    @classmethod
    def from_miniexp(cls, p: miniexp_p) -> Self:
        return cls(p.address & 3)
