import ctypes
import logging
import sys
from collections.abc import Callable
from dataclasses import dataclass

from djvulibre.ffi.ctypes_helpers import wrap_dll_function_extended
from djvulibre.ffi.exceptions import DjVuLibreLibraryLoadError


logger = logging.getLogger(__name__)


@dataclass
class LibC:
    """A ctypes wrapper around libc.

    Args:
        cdll: The ctypes interface.
    """

    cdll: ctypes.CDLL
    """The ctypes interface."""

    def __init__(self, cdll: ctypes.CDLL) -> None:
        self.cdll = cdll

    def wrap_function[**P, R](self, fun: Callable[P, R]) -> Callable[P, R]:
        """Convenience wrapper for [`wrap_dll_function_extended`][].

        Args:
            fun: A function with no body whose type hints are used to call the wrapped FFI function.

        Returns:
            The wrapped FFI function.
        """
        return wrap_dll_function_extended(self.cdll)(fun)


def _load_libc_cdll() -> ctypes.CDLL:
    match sys.platform:
        case 'win32':
            return ctypes.CDLL('msvcrt')

        case 'darwin':
            return ctypes.CDLL('libc.dylib')

        case _:
            return ctypes.CDLL(None)


def load_libc_cdll() -> LibC:
    """Load the platform's native libc.

    Returns:
        A ctypes wrapper around the library.

    Raises:
        DjVuLibreLibraryLoadError: If loading libc fails.
    """
    try:
        libc = _load_libc_cdll()
    except OSError as err:
        raise DjVuLibreLibraryLoadError(f'Could not load the native libc for platform {sys.platform}.') from err

    return LibC(libc)


libc = load_libc_cdll()
