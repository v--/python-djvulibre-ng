from djvulibre.ffi import miniexp


def test_allocation_of_miniexp() -> None:
    mvar = miniexp.minivar_alloc()
    expr = miniexp.minivar_pointer(mvar)

    # The result is a list of nil values.
    assert miniexp.miniexp_listp(expr)
    assert miniexp.miniexp_length(expr) == 2
    assert miniexp.miniexp_car(expr) == miniexp.miniexp_nil
    assert miniexp.miniexp_cdar(expr) == miniexp.miniexp_nil
    assert miniexp.miniexp_cddr(expr) == miniexp.miniexp_nil

    miniexp.minivar_free(mvar)
