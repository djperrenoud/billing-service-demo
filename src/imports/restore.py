"""Restore application state from an uploaded snapshot."""

import pickle


def restore_snapshot(upload_path):
    with open(upload_path, "rb") as fh:
        return pickle.load(fh)
