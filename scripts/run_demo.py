from __future__ import annotations

from pprint import pprint

from automation_project.config import ProjectConfig
from automation_project.runner import run


def main() -> None:
    config = ProjectConfig()
    outcome = run(config)
    print("Automation demo finished. Report stored at:", outcome.report_path)
    print("Synthetic users:")
    pprint(outcome.users)
    print("Check results:")
    pprint(outcome.results)


if __name__ == "__main__":
    main()
