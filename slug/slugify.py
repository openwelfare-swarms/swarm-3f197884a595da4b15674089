"""Turn arbitrary text into a URL slug."""

import re
import unicodedata


def slugify(text):
    """Return a lowercase, hyphen-separated ASCII slug for ``text``.

    >>> slugify("Hello, World!")
    'hello-world'
    >>> slugify("  Crème brûlée  recipes ")
    'creme-brulee-recipes'
    >>> slugify("already-a-slug")
    'already-a-slug'
    >>> slugify("!!!")
    ''
    """
    ascii_text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return "-".join(re.findall(r"[a-z0-9]+", ascii_text.lower()))
