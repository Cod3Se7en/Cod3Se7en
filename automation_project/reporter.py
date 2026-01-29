from __future__ import annotations

import json
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

from automation_project.health_checks import CheckResult


def build_report(results: Iterable[CheckResult]) -> dict:
    results_list = list(results)
    summary = {
        "total": len(results_list),
        "passed": sum(result.status == "pass" for result in results_list),
        "failed": sum(result.status == "fail" for result in results_list),
    }
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "summary": summary,
        "results": [asdict(result) for result in results_list],
    }


def write_report(report: dict, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2))
