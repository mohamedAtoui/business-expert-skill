# Business Expert

A portable skill for researching business options and turning explicit assumptions
into a practical plan. It guides discovery, research, comparison and financial
checks; it does not supply a prevalidated business idea.

## Install

Designed for Claude Code. Copy the skill to your personal skills directory:

```sh
mkdir -p ~/.claude/skills
cp -R skills/business-expert ~/.claude/skills/
python3 tools/check_installation.py ~/.claude/skills/business-expert
```

Start Claude Code in your project and invoke `/business-expert discover`.
Continue with `research`, `analyze`, `ideas`, then `plan NAME`.
[Claude Code's skill documentation](https://code.claude.com/docs/en/skills) describes
project-local installation. Other agents require their own SKILL.md loading support;
this repository's checks validate files, not every host's runtime behavior.

## What to expect

The advisor records sources, distinguishes facts from assumptions and saves work
under `state/`. Put your own context in `knowledge/`. Web access is needed for
current research; missing facts stay explicit when it is unavailable.

[The worked example](examples/monthly-model.md) shows inputs, arithmetic and limits.
To verify its operating model without calling a model:

```sh
python3 tools/check_financials.py examples/monthly-model.json
python3 -m unittest discover -s tests -v
```

`skills/` contains the workflow and reference guides, `prompts/` contains optional
starting prompts, and `tools/` contains installation and calculation checks.
These checks require Python 3.10+ and no third-party packages.

Licensed under [MIT](LICENSE).
