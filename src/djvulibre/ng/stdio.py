"""Safe wrappers around stdio function bindings."""

import ctypes
import errno
import os
import pathlib

from djvulibre.ffi import stdio
from djvulibre.ng.exceptions import DjVuLibreFileNotFoundError, DjVuLibreOSError


def _normalize_file_path(path: pathlib.Path | str | bytes) -> bytes:
    match path:
        case pathlib.Path():
            return path.as_posix().encode('utf-8')

        case str():
            return path.encode('utf-8')

        case bytes():
            return path


def fopen(path: pathlib.Path | str | bytes, mode: str | bytes) -> stdio.FILE_p:
    """Open a file.

    Arguments:
        path: A path to the file.
        mode: An optional argument describing how to open the file.

    Returns:
        A pointer at a platform-native file stream.

    Raises:
        DjVuLibreFileNotFoundError: If the file does not exist.
        DjVuLibreOSError: If opening the file fails otherwise.
    """
    stream = stdio.fopen(
        _normalize_file_path(path),
        mode.encode('utf-8') if isinstance(mode, str) else mode,
    )

    if stream == 0:
        errno_ = ctypes.get_errno()

        match errno_:
            case errno.ENOENT:
                raise DjVuLibreFileNotFoundError(os.strerror(errno_))

            case _:
                raise DjVuLibreOSError(os.strerror(errno_))

    return stream


def fclose(stream: stdio.FILE_p) -> None:
    """Flush a stream and close the underlying file descriptor.

    Arguments:
        stream: Any open stream.

    Raises:
        DjVuLibreOSError: If closing the file descriptor fails.
    """
    result = stdio.fclose(stream)

    if result != 0:
        errno_ = ctypes.get_errno()
        raise DjVuLibreOSError(os.strerror(errno_))
