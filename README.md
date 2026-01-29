# Automation Interview Value Booster

This project is a compact automation portfolio piece you can walk through in a second-round interview. It demonstrates how you structure automation work, generate deterministic data, run health checks, and produce a report that can feed dashboards or CI pipelines.

## Why this helps in interviews

- Shows you can design automation with configuration, reusable components, and reporting.
- Demonstrates your ability to think about deterministic test data.
- Provides a ready-to-demo script with clear outputs and artifacts.

## What this project does

1. Generates synthetic user data for automation scenarios.
2. Runs local health checks that are deterministic and fast.
3. Writes a JSON report that could be archived in CI.

## Quick start

```bash
python scripts/run_demo.py
```

The report is written to `reports/automation_report.json` by default.

## Interview walkthrough

Use the notes in `docs/interview_talking_points.md` to talk through:

- Architecture choices and why they scale.
- Automation principles (deterministic data, fast checks, reporting).
- How you would extend the project to API/UI tests and CI.

## Project layout

```
automation_project/
  config.py
  data_factory.py
  health_checks.py
  reporter.py
  runner.py
scripts/
  run_demo.py
docs/
  interview_talking_points.md
  project_plan.md
```
