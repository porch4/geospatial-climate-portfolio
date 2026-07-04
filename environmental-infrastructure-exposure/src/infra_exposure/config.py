"""Project configuration helpers."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ProjectConfig:
    """Central project paths and defaults."""

    project_root: Path = Path(__file__).resolve().parents[3]

    @property
    def data_dir(self) -> Path:
        """Return the top-level data directory."""

        return self.project_root / "data"

    @property
    def outputs_dir(self) -> Path:
        """Return the top-level outputs directory."""

        return self.project_root / "outputs"
