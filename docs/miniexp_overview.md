# miniexp overview

The header [`miniexp.h`](https://sourceforge.net/p/djvu/djvulibre-git/ci/master/tree/libdjvu/miniexp.h) is very richly commented and should be consulted for details. The corresponding API reference for our bindings can be found at [`djvulibre.ffi.miniexp`](./reference/djvulibre/ffi/miniexp).

This document is only an outline of the public API.

## miniexp

A "miniexp" is a particular implementation of S-expressions used through the library.

There are several "primitive" kinds of miniexps:

* Numbers (integers)
* Symbols (string identifiers)
* Lists
* Objects

Objects encompass arbitrary subtypes - for example, strings and "floatnum" miniexps are objects.

We expose `miniexp_p` as an opaque pointer to a miniexp.

## minivar

A "minivar" is a a garbage-collected miniexp wrapper.

We expose `minivar_p` as an opaque pointer to a minivar.
