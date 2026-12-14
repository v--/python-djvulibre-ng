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

## minivar

A "minivar" is a a garbage-collected miniexp wrapper.

Our entry point is `minivar_p` - an opaque pointer to a minivar. The C API exposes `minivar_t` as a struct, however it is only used through its pointers, and the implementation suggests that it should be treated as an opaque pointer.
