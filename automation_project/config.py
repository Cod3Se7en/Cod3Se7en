from __future__ import annotations

from dataclasses import dataclass, field
from datetime import timedelta
from pathlib import Path


@dataclass(frozen=True)
class ProjectConfig:
    """Configuration for running the automation demo."""

    workspace: Path = field(default_factory=lambda: Path.cwd())
    report_dir: Path = field(default_factory=lambda: Path.cwd() / "reports")
    data_seed: int = 42
    timeout: timedelta = timedelta(seconds=3)

    @property
    def report_path(self) -> Path:
        return self.report_dir / "automation_report.json"
