# Maintainer tools testing

Claude skills for making my life easier. Dangerously.

NOTE: You probably don't want to use this CLAUDE.md, or the skill-creator skill; this is autonomously self-improving,
and I will likely fork the individual skills off into ~/.claude to use irl.

## Chezmoi Drift

A Claude skill for analyzing the current state of your [Chezmoi](https://github.com/twpayne/chezmoi). 

- Created using Opus 4.6 and skill-creator @1ed29a0 2026-02-06
- Invoke it with "Analyze my chezmoi" or similar, in Claude Code.

This is a test, this is only a test. I try to wrangle the clanker using Claude permissions (`.claude/settings.json`).
Skills do officially support tool permissions, but currently only Allow rules; we need Deny rules.

### Chezmoi docs
I generated the skill initially using the Chezmoidocs, which I packaged using Repomix. Run `build-repomix.sh` to update the docs file,
and then ask the clanker to read it and update the skill using the skill-creator skill (it will do this itself without prompting, usually).

- Docs generated 2026-02-06, see the shell script for the files included, it could probably be more accurate.
- Using `npx` for Repomix, so no dependencies required.

## Updating Skills
I've had to package the Anthropic skill creator (by copying it from their git repo); I am iterating on the skill,
and the skill-creator ships with a packager to generate a .skill file. I am also adding custom instructions relevant to creating maintenance skills. 

- I am aggressively asking it to to make repetitive tasks deterministic by writing code (you'll find this instruction in CLAUDE.md).
- I have updated the skill-creator to package skill scripts in an isolated way using `uvx`, and may need to do the same with `npx`.


### Dependencies
- uv (astral.sh)
