# Working in this repository

Read [Agent.md](Agent.md) and [PROJECT.md](PROJECT.md) for the current scope. Follow [DOC.md](DOC.md) when editing documentation.

- Keep baseline checkpoints immutable. Track the source revision, target tensor, candidate settings, environment and evidence when adding experiments.
- Label toy demonstrations and planning assumptions. Record empirical claims alongside the run that supports them.
- Keep secrets, unlicensed third-party artifacts and local experiment outputs out of Git.
- Run `python3 .github/scripts/check-project-docs.py` for changes to documentation or repository layout.
- Use a pull request for changes to protected `main`. Remove temporary branches after the merge when you have access.
