"""Typed bindings for several functions from stdio.h."""

import ctypes
from typing import Annotated

from djvulibre.ffi.cdll.libc import libc
from djvulibre.ffi.ctypes_helpers import CType, CTypesOpaquePointer


class FILE_p(CTypesOpaquePointer):
    """An opaque pointer to platform-native file stream."""


@libc.wrap_function
def fopen(
    path: Annotated[bytes, CType(ctypes.c_char_p)],
    mode: Annotated[bytes, CType(ctypes.c_char_p)],
) -> FILE_p:
    """Open a file.

    Arguments:
        path: A path to the file.
        mode: An optional argument describing how to open the file.

    Returns:
        A pointer at a platform-native file stream on success and 0 on failure (with `errno` set).
    """


@libc.wrap_function
def fclose(stream: FILE_p) -> Annotated[int, CType(ctypes.c_int)]:
    """Flush a stream and close the underlying file descriptor.

    Arguments:
        stream: Any open stream.

    Returns:
        0 upon success and EOF otherwise (with `errno` set).
    """
