"""A garbage-collected wrapper for miniexps."""
# ruff: file-ignore[non-camel-case-class-name]
# mypy: disable-error-code=empty-body


import ctypes
from typing import Annotated

from djvulibre.ffi.ctypes_helpers import CType, CtypesOpaquePointer
from djvulibre.ffi.libdjvulibre import libdjvulibre

from .miniexp import miniexp_p


class minivar_p(CtypesOpaquePointer):
    """An opaque pointer to a minivar.

    The C API exposes `minivar_p` as a struct, however it is only used through its pointers,
    and the implementation suggests that it should be treated as an opaque pointer.
    """


@libdjvulibre.wrap_function
def minilisp_gc() -> None:
    """Invoke the garbage collector."""


@libdjvulibre.wrap_function
def minilisp_info() -> None:
    """Print garbage collector statistics."""


@libdjvulibre.wrap_function
def minilisp_acquire_gc_lock(x: miniexp_p) -> miniexp_p:
    """Acquire a lock for the garbage collector.

    Calls to this function can be nested.

    Args:
        x: A dummy value. The role of this argument is for the function signature to be consistent with [`minilisp_release_gc_lock`][].

    Returns:
        The dummy value passed.
    """


@libdjvulibre.wrap_function
def minilisp_release_gc_lock(x: miniexp_p) -> miniexp_p:
    """Release a garbage collector lock.

    Calls to this function can be nested.

    Args:
        x: A dummy value to be preserved in case garbage collection runs during the release.

    Returns:
        The dummy value passed.
    """


@libdjvulibre.wrap_function
def minivar_alloc() -> minivar_p:
    """Allocate a minivar.

    Returns:
        A newly created minivar.
    """


@libdjvulibre.wrap_function
def minivar_free(v: minivar_p) -> None:
    """Free an allocated minivar.

    Args:
        v: A pointer to the minivar to free.
    """


@libdjvulibre.wrap_function
def minivar_pointer(v: minivar_p) -> miniexp_p:
    """Get a pointer to the underlying miniexp of a minivar.

    Args:
        v: The minivar whose miniexp we want to retrieve.
    """


@libdjvulibre.wrap_function
def minilisp_debug(debugflag: Annotated[int, CType(ctypes.c_int)]) -> None:
    """Toggles debug mode, in which the garbage collector runs more often.

    Args:
        debugflag: An integer that disables debug mode if it is zero and enables it otherwise.
    """


@libdjvulibre.wrap_function
def minilisp_finish() -> None:
    """Deallocate everything."""
