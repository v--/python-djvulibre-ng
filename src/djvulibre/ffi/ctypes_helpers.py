"""This module contains utilities for ctypes."""

import ctypes
import functools
import types
import typing
from collections.abc import Callable
from dataclasses import dataclass
from typing import TYPE_CHECKING


@dataclass
class CType:
    """Class for annotating overrides of automated ctypes annotations.

    Args:
        override: The type to use for ctypes's argument system.
    """

    override: type
    """The type to use for ctypes's argument system."""


def _map_type_hint(hint: type) -> type | None:
    if (metadata := getattr(hint, '__metadata__', None)):
        for item in metadata:
            if isinstance(item, CType):
                return item.override

    if hint is types.NoneType:
        return None

    return hint


def wrap_dll_function_extended[**P, R](dll: ctypes.CDLL) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Wrap a function from a dynamic library based on a Python function's type hint.

    Based on the Python 3.16 method with the same name, but with added support for return type overrides.

    Args:
        dll: The ctypes library wrapper.

    Returns:
        A decorator that takes a Python function and exposes the corresponding FFI function based on its name and type.
    """

    def decorator(fun: Callable[P, R]) -> Callable[P, R]:
        hints = typing.get_type_hints(fun, include_extras=True)
        impl = getattr(dll, fun.__name__)
        functools.update_wrapper(impl, fun)
        impl.restype = _map_type_hint(hints.pop('return'))
        impl.argtypes = [_map_type_hint(hint) for hint in hints.values()]
        return impl

    return decorator


class CTypesOpaquePointer(ctypes.c_void_p):
    """An base class for opaque pointers.

    Unlike for c_void_p, identity and equality is based on the pointer's address.
    """

    @property
    def address(self) -> int:
        """The pointer address."""
        return self.value or 0

    @property
    def is_null(self) -> bool:
        """Whether this is a zero pointer."""
        return self.value is None

    def __hash__(self) -> int:
        return self.address

    def __eq__(self, other: object) -> bool:
        if isinstance(other, ctypes.c_void_p):
            return self.address == (other.value or 0)

        return False


if TYPE_CHECKING:
    class CTypesStructPointer[T: ctypes._CData](ctypes._Pointer[T]):
        """An base class for opaque pointers.

        Unlike for c_void_p, identity and equality is based on the pointer's address.
        """

        _type_: type[T]
else:
    # ruff: ignore[eq-without-hash]
    class CTypesStructPointer[T: ctypes._CData](ctypes._Pointer):
        def __eq__(self, other: object) -> bool:
            if isinstance(other, ctypes._Pointer):
                return self.contents == other.contents

            return False
