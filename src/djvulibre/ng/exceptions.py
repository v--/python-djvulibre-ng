from djvulibre.exceptions import DjVuLibreError


class DjVuLibreNGError(DjVuLibreError):
    pass


class DjVuLibreOSError(DjVuLibreNGError, OSError):
    pass


class DjVuLibreFileNotFoundError(DjVuLibreNGError, FileNotFoundError):
    pass
