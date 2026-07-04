"""Spatial validation utilities."""

from __future__ import annotations

from typing import Any


def validate_geometry_records(records: list[dict[str, Any]]) -> list[str]:
    """Validate geometry-like records.

    TODO:
    - Define the project's spatial validation rules.
    - Add checks for geometry presence, empties, validity, and CRS metadata.
    """

    raise NotImplementedError("TODO: implement spatial validation rules.")
