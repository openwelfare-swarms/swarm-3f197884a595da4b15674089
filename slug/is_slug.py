"""Check whether a string is a slug."""

import re

_SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def is_slug(s):
    """Return True iff s is lowercase a-z0-9 groups joined by single hyphens.

    >>> is_slug("hello-world-2")
    True
    >>> is_slug("Hello-World")
    False
    >>> is_slug("a--b")
    False
    >>> is_slug("-a")
    False
    >>> is_slug("")
    False
    >>> is_slug("abc\\n")
    False
    """
    return isinstance(s, str) and _SLUG.fullmatch(s) is not None
