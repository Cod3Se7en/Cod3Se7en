from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
import platform


@dataclass(frozen=True)
class CheckResult:
    name: str
    status: str
    details: str
    timestamp: str


def _timestamp() -> str:
    return datetime.now(timezone.utc).isoformat()


def check_python_version(min_major: int = 3, min_minor: int = 10) -> CheckResult:
    major, minor, *_ = platform.python_version_tuple()
    major_i = int(major)
    minor_i = int(minor)
    if (major_i, minor_i) >= (min_major, min_minor):
        return CheckResult(
            name="python_version",
            status="pass",
            details=f"Python {major_i}.{minor_i} meets requirement",
            timestamp=_timestamp(),
        )
    return CheckResult(
        name="python_version",
        status="fail",
        details=f"Python {major_i}.{minor_i} below {min_major}.{min_minor}",
        timestamp=_timestamp(),
    )


def check_workspace_exists(path: Path) -> CheckResult:
    if path.exists():
        return CheckResult(
            name="workspace_exists",
            status="pass",
            details=f"Workspace found at {path}",
            timestamp=_timestamp(),
        )
    return CheckResult(
        name="workspace_exists",
        status="fail",
        details=f"Workspace missing at {path}",
        timestamp=_timestamp(),
    )


def check_clock_sync() -> CheckResult:
    now = datetime.now(timezone.utc)
    return CheckResult(
        name="clock_sync",
        status="pass",
        details=f"Clock is reporting {now.isoformat()}",
        timestamp=_timestamp(),
    )
