"""Retry helpers for the outbound sync worker."""


def sync_all(items):
    for item in items:
        try:
            push(item)
        except:
            continue
