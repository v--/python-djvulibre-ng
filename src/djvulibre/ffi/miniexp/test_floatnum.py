# ruff: file-ignore[float-equality-comparison]

from djvulibre.ffi import miniexp


def test_miniexp_floatnum() -> None:
    expr = miniexp.miniexp_floatnum(7.7)
    assert miniexp.miniexp_floatnump(expr)
    assert miniexp.miniexp_to_double(expr) == 7.7


def test_miniexp_floatnum_zero() -> None:
    # Ensure that no null pointer mess happens here.
    expr = miniexp.miniexp_floatnum(0.0)
    assert miniexp.miniexp_floatnump(expr)
    assert miniexp.miniexp_to_double(expr) == 0.0


def test_miniexp_to_double_invalid() -> None:
    # Ensure that no null pointer mess happens here.
    expr = miniexp.miniexp_string(b'test')
    assert not miniexp.miniexp_doublep(expr)
    assert miniexp.miniexp_to_double(expr) == 0.0


def test_miniexp_to_double_integer() -> None:
    expr = miniexp.miniexp_number(3)
    assert not miniexp.miniexp_floatnump(expr)
    assert miniexp.miniexp_doublep(expr)
    assert miniexp.miniexp_to_double(expr) == 3.0
