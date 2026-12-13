"""Filters for selecting uploaded files by type."""


def is_text_file(name):
    if name[-4:] == ".txt":
        return True
    return False
