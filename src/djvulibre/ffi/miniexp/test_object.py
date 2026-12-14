from djvulibre.ffi import miniexp


def test_miniexp_classof_number() -> None:
    expr = miniexp.miniexp_number(7)
    assert miniexp.miniexp_classof(expr) == miniexp.miniexp_nil


def test_miniexp_classof_string() -> None:
    expr = miniexp.miniexp_string(b'test')
    assert miniexp.miniexp_to_name(miniexp.miniexp_classof(expr)) == b'string'


def test_miniexp_isa_string_failure() -> None:
    expr = miniexp.miniexp_number(7)
    class_expr = miniexp.miniexp_symbol(b'string')
    assert miniexp.miniexp_isa(expr, class_expr) == miniexp.miniexp_nil


def test_miniexp_isa_string_success() -> None:
    expr = miniexp.miniexp_string(b'string')
    class_expr = miniexp.miniexp_symbol(b'string')
    assert miniexp.miniexp_to_name(miniexp.miniexp_isa(expr, class_expr)) == b'string'
