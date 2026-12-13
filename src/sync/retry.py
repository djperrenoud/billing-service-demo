"""Retry helpers for the outbound sync worker."""

import logging

log = logging.getLogger(__name__)


def push(item):
    raise NotImplementedError


def sync_all(items):
    for item in items:
        try:
            push(item)
        except:
            continue