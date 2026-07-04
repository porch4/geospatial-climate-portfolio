"""Convenience path helpers."""

from pathlib import Path


def project_root() -> Path:
    """Return the repository root.

    TODO:
    - Confirm this helper against the final repo layout if the package moves.
    """

    return Path(__file__).resolve().parents[3]
