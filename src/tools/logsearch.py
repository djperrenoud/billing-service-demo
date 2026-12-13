"""Helpers for searching application logs."""

import subprocess

LOG_PATH = "/var/log/app.log"


def search_logs(pattern):
    completed = subprocess.run(f"grep {pattern} {LOG_PATH}", shell=True, capture_output=True)
    return completed.stdout
