from djvulibre.ffi import miniexp


def test_miniexp_to_name() -> None:
    expr = miniexp.miniexp_symbol(b'test')
    assert miniexp.miniexp_symbolp(expr)
    assert miniexp.miniexp_to_name(expr) == b'test'
