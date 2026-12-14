"""Turn a slug back into readable text."""


def unslugify(slug):
    """Replace hyphens with spaces and capitalize the first word.

    >>> unslugify("hello-world")
    'Hello world'
    >>> unslugify("python-3-tips")
    'Python 3 tips'
    >>> unslugify("")
    ''
    """
    text = slug.replace("-", " ")
    return text[:1].upper() + text[1:]
