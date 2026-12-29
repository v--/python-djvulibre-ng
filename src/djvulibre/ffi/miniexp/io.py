"""Input and output of miniexps."""

import ctypes
from enum import IntEnum
from typing import TYPE_CHECKING, Annotated

from djvulibre.ffi.ctypes_helpers import CType, CtypesOpaquePointer
from djvulibre.ffi.libdjvulibre import libdjvulibre

from .miniexp import miniexp_p
from .minivar import minivar_p


class FILE_p(CtypesOpaquePointer):
    """An opaque pointer to libc open files."""


# ruff: disable[multiple-spaces-after-operator]
class MiniExpIOFlag(IntEnum):
    """Flags used to configure miniexp printing."""

    PRINT_7_BITS =       0x1
    """Cause all other non ASCII characters to be escaped."""

    U4_ESCAPE =          0x2
    """Authorize using the short (\\u) UTF-8 escape sequences. Their absence may force using surrogate short escape sequences or only octal sequences."""

    U6_ESCAPE =          0x4
    """Authorize using the long (\\U) UTF-8 escape sequences. Their absence may force using surrogate short escape sequences or only octal sequences."""

    QUOTE_MORE_SYMBOLS = 0x20
    """Causes the output code to also quote all symbols that start with a digit or with a sign character followed by another character."""
# ruff: enable[multiple-spaces-after-operator]


class miniexp_io_s(ctypes.Structure):
    """A structure used to describe how to perform input/output operations."""

    def fputs(self, io: 'miniexp_io_p', s: Annotated[bytes, CType(ctypes.c_char_p)]) -> ctypes.c_int:
        """Abstract method used to write a string to an I/O stream. By default the eponymous libc function.

        The return value is discarded.
        """

    def fgetc(self, io: 'miniexp_io_p') -> ctypes.c_int:
        """Abstract method used to read a character from an I/O stream. By default the eponymous libc function.

        The return value is discarded.
        """

    def ungetc(self, io: 'miniexp_io_p', n: ctypes.c_int) -> ctypes.c_int:
        """Abstract method used to put back a read character from an I/O stream. By default the eponymous libc function.

        The return value is discarded.
        """

    p_macrochar: ctypes.c_void_p
    """An array of parsers whose c-th element is used to parse ASCII character c, as long as [`p_macroqueue`][] is nonzero.

    Each parser should accept a [`miniexp_io_p`][] parameter and return a `miniexp_p`.
    """

    p_diezechar: ctypes.c_void_p
    """An array of parsers whose c-th element is used to parse # followed by ASCII character c, as long as [`p_macroqueue`][] is nonzero.

    Each parser should accept a [`miniexp_io_p`][] parameter and return a `miniexp_p`.
    """

    data: ctypes.c_void_p
    """An array whose first element is a [`FILE_p`][] for stdin and whose second element is a [`FILE_p`][] for stdout."""

    p_flags: 'ctypes._Pointer[ctypes.c_int]'
    """If nonzero, points to a [`MiniExpIOFlag`][] flag that customizes the printing operation."""

    p_macroqueue: minivar_p
    """Used for parsing via [`p_macrochar`][] and [`p_diezechar`][]."""

    p_reserved: minivar_p
    """No current application."""


if not TYPE_CHECKING:
    miniexp_io_p = ctypes.POINTER(miniexp_io_s)
    """A pointer to a [`miniexp_io_s`][] object."""
else:
    miniexp_io_p = ctypes._Pointer[miniexp_io_s]


miniexp_io_s._fields_ = [
    ('fputs', ctypes.CFUNCTYPE(miniexp_p, miniexp_io_p, ctypes.c_char_p)),
    ('fgetc', ctypes.CFUNCTYPE(miniexp_p, miniexp_io_p, ctypes.c_char_p)),
    ('ungetc', ctypes.CFUNCTYPE(miniexp_p, miniexp_io_p, ctypes.c_int)),
    ('p_macrochar', ctypes.CFUNCTYPE(miniexp_p, miniexp_io_p)),
    ('p_diezechar', ctypes.CFUNCTYPE(miniexp_p, miniexp_io_p)),
    ('data', ctypes.c_void_p * 4),
    ('p_flags', ctypes.POINTER(ctypes.c_int)),
    ('p_macroqueue', minivar_p),
    ('p_reserved', minivar_p),
]

miniexp_io = miniexp_io_s.in_dll(libdjvulibre.cdll, 'miniexp_io')
"""The default [`miniexp_io_s`][] based on libc's standard functions."""


@libdjvulibre.wrap_function
def miniexp_pname(p: miniexp_p, width: Annotated[int, CType(ctypes.c_int)]) -> miniexp_p:
    """Construct a textual representation of a miniexp.

    This function can cause a garbage collection to occur.

    Args:
        p: Any miniexp.
        width: The intended number of columns before a line break. Set the width to zero for no like breaks.

    Returns:
        A string miniexp containing the textual representation of `p`.
    """


@libdjvulibre.wrap_function
def miniexp_io_init(io: miniexp_io_p) -> None:
    """Initialize a default structure that reads from stdin and prints to stdout.

    Args:
        io: The IO object to initialize.
    """


@libdjvulibre.wrap_function
def miniexp_io_set_output(io: miniexp_io_p, f: FILE_p) -> None:
    """Override the file descriptor used for output.

    Args:
        io: The IO object to update the descriptor for.
        f: The descriptor to use for output.
    """


@libdjvulibre.wrap_function
def miniexp_io_set_input(io: miniexp_io_p, f: FILE_p) -> None:
    """Override the file descriptor used for input.

    Args:
        io: The IO object to update the descriptor for.
        f: The descriptor to use for input.
    """


@libdjvulibre.wrap_function
def miniexp_read_r(io: miniexp_io_p) -> miniexp_p:
    """Read a miniexp by repeatedly invoking [`miniexp_io_s.fgetc`][] and [`miniexp_io_s.ungetc`][].

    Args:
        io: The IO object to use for printing.

    Returns:
        The parsed miniexp on success and [`miniexp_dummy`][] on error.
    """


@libdjvulibre.wrap_function
def miniexp_prin_r(io: miniexp_io_p, p: miniexp_p) -> None:
    """Print a miniexp by repeatedly invoking [`miniexp_io_s.fputs`][].

    This function is safe to call anytime.

    Args:
        io: The IO object to use for printing.
        p: The miniexp whose textual expression to print.
    """


@libdjvulibre.wrap_function
def miniexp_print_r(io: miniexp_io_p, p: miniexp_p) -> None:
    """Print a miniexp by repeatedly invoking [`miniexp_io_s.fputs`][], and then output a final newline character.

    Args:
        io: The IO object to use for printing.
        p: The miniexp whose textual expression to print.
    """


@libdjvulibre.wrap_function
def miniexp_pprin_r(io: miniexp_io_p, p: miniexp_p, w: Annotated[int, CType(ctypes.c_int)]) -> None:
    """Print a miniexp with line breaks by repeatedly invoking [`miniexp_io_s.fputs`][].

    Args:
        io: The IO object to use for printing.
        p: The miniexp whose textual expression to print.
        w: The intended number of columns before a line break. Set the width to zero for no like breaks.
    """


@libdjvulibre.wrap_function
def miniexp_pprint_r(io: miniexp_io_p, p: miniexp_p, w: Annotated[int, CType(ctypes.c_int)]) -> None:
    """Print a miniexp with line breaks by repeatedly invoking [`miniexp_io_s.fputs`][], and then output a final newline character.

    Args:
        io: The IO object to use for printing.
        p: The miniexp whose textual expression to print.
        w: The intended number of columns before a line break. Set the width to zero for no like breaks.
    """


@libdjvulibre.wrap_function
def miniexp_read() -> miniexp_p:
    """Read a miniexp using [`miniexp_read_r`][] and the default [`miniexp_io`][]."""


@libdjvulibre.wrap_function
def miniexp_prin(p: miniexp_p) -> None:
    """Print a miniexp using [`miniexp_prin`][] and the default [`miniexp_io`][]."""


@libdjvulibre.wrap_function
def miniexp_print(p: miniexp_p) -> None:
    """Print a miniexp using [`miniexp_print`][] and the default [`miniexp_io`][]."""


@libdjvulibre.wrap_function
def miniexp_pprin(p: miniexp_p, w: Annotated[int, CType(ctypes.c_int)]) -> None:
    """Print a miniexp using [`miniexp_pprin`][] and the default [`miniexp_io`][]."""


@libdjvulibre.wrap_function
def miniexp_pprint(p: miniexp_p, w: Annotated[int, CType(ctypes.c_int)]) -> None:
    """Print a miniexp using [`miniexp_pprint`][] and the default [`miniexp_io`][]."""
