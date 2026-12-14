import pytest

from djvulibre.ffi import miniexp


def test_miniexp_number() -> None:
    expr = miniexp.miniexp_number(7)
    assert miniexp.miniexp_numberp(expr)
    assert miniexp.miniexp_to_int(expr) == 7


def test_miniexp_number_zero() -> None:
    # Ensure that no null pointer mess happens here.
    expr = miniexp.miniexp_number(0)
    assert miniexp.miniexp_numberp(expr)
    assert miniexp.miniexp_to_int(expr) == 0


def test_miniexp_number_large() -> None:
    with pytest.raises(OverflowError):
        miniexp.miniexp_number(2 ** 64)
