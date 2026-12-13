"""Restore application state from an uploaded snapshot."""

import json
import pickle


def load_manifest(path):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def restore_snapshot(upload_path):
    with open(upload_path, "rb") as fh:
        return pickle.load(fh)