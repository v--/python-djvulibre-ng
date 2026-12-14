# python-djvulibre-ng

[![Tests](https://github.com/v--/python-djvulibre-ng/actions/workflows/test.yml/badge.svg)](https://github.com/v--/python-djvulibre-ng/actions/workflows/test.yml)

This project implements bindings for [`libdjvulibre`](https://djvu.sourceforge.net/).

It is merely a prototype at the moment --- I want to stress-test some of the basics as much as possible prior to committing to it. I am currently stuck at making compilation on Windows work reliably.

I plan to use `GPL-2.0-or-later`, like DjVuLibre itself, compared to `GPL-2.0-only` for [python-djvulibre](https://github.com/jwilk-archive/python-djvulibre) (the reason why I started this project from scratch instead of contributing).

## Structure

The bulk of the project is a [ctypes](https://docs.python.org/3/library/ctypes.html) FFI-based recreation of the public C API for libdjvulibre from `miniexp.h` and `ddjvuapi.h`. The corresponding Python module is [`djvulibre.ffi`](./src/djvulibre/ffi) The bindings are simply type annotations and doc strings, which should remain as-is if we implement bindings via native extensions.

> [!NOTE]
> I initially planned to expose bindings using [pybind11](https://pybind11.readthedocs.io/en/stable/index.html), but it turned out to need a lot of workarounds for libdjvulibre. I also tried [nanobind](https://github.com/wjakob/nanobind) and encountered the same issues. The other native options were [SWIG](https://www.swig.org/) and [Cython](https://cython.org/), both of which have their subtleties.

On UNIX systems, we rely on `djvulibre` being installed and discoverable. As explained in the [documentation of `meson-python`](https://mesonbuild.com/meson-python/how-to-guides/shared-libraries.html)), Windows lacks [RPATH](https://en.wikipedia.org/wiki/Rpath) support, so we inject `djvulibre` into the wheel file via a [Hatch hook](./src/helpers/hatch_build.py). This requires downloading, via `uv run poe fetch-bin`, an unofficial 64-bit Windows binary from my [`djvulibre-bin`](https://github.com/v--/djvulibre-bin) repository.

> [!NOTE]
> There are a lot of tests using either forged or public-domain documents from my [`djvu-fixtures`](https://github.com/v--/djvu-fixtures) repository.
