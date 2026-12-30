import ctypes
import os
import pathlib

import pytest

from djvulibre.ffi import miniexp


class TestPname:
    def test_number(self) -> None:
        expr = miniexp.miniexp_number(3)
        pname = miniexp.miniexp_pname(expr, 0)
        assert miniexp.miniexp_to_str(pname) == b'3'

    def test_string(self) -> None:
        expr = miniexp.miniexp_string(b'test')
        pname = miniexp.miniexp_pname(expr, 0)
        assert miniexp.miniexp_to_str(pname) == b'"test"'

    def test_unicode(self) -> None:
        expr = miniexp.miniexp_string('⧦'.encode())
        pname = miniexp.miniexp_pname(expr, 0)
        encoded = miniexp.miniexp_to_str(pname)
        assert encoded == b'"\xe2\xa7\xa6"'
        assert encoded[1:4].decode() == '⧦'

    def test_pair_of_numbers(self) -> None:
        expr = miniexp.miniexp_cons(miniexp.miniexp_number(2), miniexp.miniexp_number(3))
        pname = miniexp.miniexp_pname(expr, 0)
        assert miniexp.miniexp_to_str(pname) == b'(2 . 3)'

    def test_nested_pairs_of_numbers(self) -> None:
        expr = miniexp.miniexp_cons(
            miniexp.miniexp_number(2),
            miniexp.miniexp_cons(
                miniexp.miniexp_number(3),
                miniexp.miniexp_nil,
            ),
        )

        pname = miniexp.miniexp_pname(expr, 0)
        assert miniexp.miniexp_to_str(pname) == b'(2 3)'

    def test_floatnum(self) -> None:
        expr = miniexp.miniexp_floatnum(3.1415926535)  # ruff: ignore[hardcoded-math-constant]
        pname = miniexp.miniexp_pname(expr, 0)
        assert miniexp.miniexp_to_str(pname) == b'3.141593'

    def test_symbol(self) -> None:
        expr = miniexp.miniexp_symbol(b'sym')
        pname = miniexp.miniexp_pname(expr, 0)
        assert miniexp.miniexp_to_str(pname) == b'sym'

    def test_symbol_escape(self) -> None:
        expr = miniexp.miniexp_symbol(b'(2 . 3)')
        pname = miniexp.miniexp_pname(expr, 0)
        assert miniexp.miniexp_to_str(pname) == b'|(2 . 3)|'

    def test_symbol_pipe_escape(self) -> None:
        expr = miniexp.miniexp_symbol(b'|')
        pname = miniexp.miniexp_pname(expr, 0)
        assert miniexp.miniexp_to_str(pname) == b'||||'


@pytest.mark.skipif(os.name != 'posix', reason='A POSIX environment required for this test.')
def test_change_miniexp_io_input(tmp_path: pathlib.Path) -> None:
    libc = ctypes.CDLL(None)
    libc.fopen.argtypes = [ctypes.c_char_p]
    libc.fopen.restype = miniexp.FILE_p

    file_path = tmp_path / 'stdout.txt'
    file_path.write_text('"test"', 'utf-8')

    f = libc.fopen(file_path.as_posix().encode('utf-8'), b'r')

    io_s = miniexp.miniexp_io_s()
    io_p = miniexp.miniexp_io_p(io_s)
    miniexp.miniexp_io_init(io_p)
    miniexp.miniexp_io_set_input(io_p, f)

    expr = miniexp.miniexp_read_r(io_p)
    libc.fclose(f)

    pname = miniexp.miniexp_pname(expr, 0)
    assert miniexp.miniexp_to_str(pname) == b'"test"'


@pytest.mark.skipif(os.name != 'posix', reason='A POSIX environment required for this test.')
def test_change_miniexp_io_output(tmp_path: pathlib.Path) -> None:
    libc = ctypes.CDLL(None)
    libc.fopen.argtypes = [ctypes.c_char_p]
    libc.fopen.restype = miniexp.FILE_p

    file_path = tmp_path / 'stdin.txt'
    f = libc.fopen(file_path.as_posix().encode('utf-8'), b'w')

    io_s = miniexp.miniexp_io_s()
    io_p = miniexp.miniexp_io_p(io_s)
    miniexp.miniexp_io_init(io_p)
    miniexp.miniexp_io_set_output(io_p, f)

    expr = miniexp.miniexp_string(b'test')
    miniexp.miniexp_prin_r(io_p, expr)
    libc.fclose(f)

    assert file_path.read_text('utf-8') == '"test"'
