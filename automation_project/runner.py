from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from automation_project.config import ProjectConfig
from automation_project.data_factory import DataFactory, SyntheticUser
from automation_project.health_checks import (
    CheckResult,
    check_clock_sync,
    check_python_version,
    check_workspace_exists,
)
from automation_project.reporter import build_report, write_report


@dataclass(frozen=True)
class RunOutcome:
    users: Iterable[SyntheticUser]
    results: Iterable[CheckResult]
    report_path: str


def run(config: ProjectConfig) -> RunOutcome:
    factory = DataFactory(config.data_seed)
    users = list(factory.users(3))
    results = [
        check_python_version(),
        check_workspace_exists(config.workspace),
        check_clock_sync(),
    ]
    report = build_report(results)
    write_report(report, config.report_path)
    return RunOutcome(users=users, results=results, report_path=str(config.report_path))
