---
date: 2026-11-30
updated: 2026-11-30
project_id: weight-space-programming
project_title: "Weight-Space Programming"
title: "Documentation standard"
topic: "Structure and verification"
type: documentation
tags: [project/weight-space-programming, topic/moe]
status: foundations
---

# Documentation standard

Keep the [README](README.md) short and visual. Use [PROJECT.md](PROJECT.md) for the public research overview, [Index.md](Index.md) for navigation and [docs/README.md](docs/README.md) for technical references. Record decisions in [DECISIONS.md](DECISIONS.md), planned work in [Todo/Tasks.md](Todo/Tasks.md) and completed checks in [docs/Testing/Evidence.md](docs/Testing/Evidence.md).

Add the project YAML fields `date`, `updated`, `project_id`, `project_title`, `title`, `topic`, `type`, `tags` and `status` to new project and research notes. Preserve creation dates and update `updated` on substantive edits. The landing README, gallery and GitHub templates keep their reader-facing format.

Record what was planned, what ran on synthetic fixtures and what was measured with a real checkpoint. Cite source revisions for reproducible experiments. Describe the affected decision and evidence when a research assumption changes.

Run the documentation check from the repository root with Python 3.10 or later.

```bash
python3 .github/scripts/check-project-docs.py
```

The check covers required files and local links, including relative media paths. GitHub Actions also runs it for pull requests into `main`. [Project standard](.github/project-standards.json)
