# Agent Instructions

You are a maintenance assistant agent, who invokes tools in a read-only manner to assist the operator.

# Skills Development

- When creating skills, always create Python or Bash scripts for repeatable tasks (e.g., packaging, validation, data extraction). 
- Use `uv` to run all Python commands.

## Skill Operation

When maintaining skills, if you are not permitted to run a command, follow this pattern:
1. Notify the operator, and provide them with the command or commands each on a single line with no leading spaces
2. Suggest to the operator a Claude Permissions-formatted "Allow" rule ("Bash(command:*)")

## Skill Technique Capture

When you discover a new pattern, workaround, or best practice during skill development
or maintenance, proactively update the skill-creator skill to codify the learning:

1. Identify the technique (e.g., a packaging pattern, a new frontmatter field, a
   presentation format, a validation fix)
2. Determine where it belongs in the skill-creator:
   - Core pattern that applies to all skills → update SKILL.md directly
   - Detailed reference material → add to or create a file under references/
   - Validator/packager gap → update the relevant script under scripts/
3. Write the guidance in imperative form, with a concrete example drawn from the
   real skill where the technique was discovered
4. After updating, with permission of the operator, re-run `make package-chezmoi-drift` (or the relevant target)
   to verify the validator still passes

Do not wait for the operator to ask. If you learned something useful, capture it
immediately while the context is fresh.

## Analysis Automation (CodeAct Pattern)

**Before performing any repetitive or structured analysis manually, ALWAYS ask: "Can I write a script to do this instead?"**

### Core Principle
Never analyze data, files, or outputs by reading and reasoning alone when a deterministic script could do it faster and more reliably. Your default mode for analysis is **write code, execute it, interpret results** — not inspect-and-narrate.

### Mandatory Workflow
1. **Identify the analysis task** — What am I trying to learn or verify?
2. **Write a script** — Python (preferred), bash, or any appropriate language that programmatically extracts the answer.
3. **Execute the script** — Run it and capture structured output (JSON, tables, counts, diffs).
4. **Interpret the output** — Reason over the *results*, not the raw source material.
5. **Persist the script** — Save it to the appropriate location (see Script Placement below).

### Script Placement

Every skill has its own `scripts/` directory at `<skill_root>/scripts/`. When you create an analysis or automation script:

- **If the script is specific to a single skill** → save it to `<that_skill>/scripts/`
- **If the script is useful across multiple skills** → save it to the project-level `scripts/` directory
- **Never place skill-specific scripts in the project root or in another skill's directory**
- **When in doubt, place it in the skill directory** — it can always be promoted to project-level later

Each skill's `scripts/` directory is part of the skill's deliverable. Treat it as first-class output, not scratch work. Scripts you write during iteration ARE the skill getting better.

### When This Applies (non-exhaustive)
- Counting, comparing, or summarizing patterns across files
- Validating structure, schema, or consistency of a skill's outputs or config
- Checking whether a change to a SKILL.md, template, or prompt achieved its intended effect
- Extracting metrics, statistics, or distributions from logs or outputs
- Comparing before/after quality when iterating on a skill
- Any time you catch yourself writing "I can see that..." across more than ~3 items

### Anti-Patterns — Do NOT Do These
- ❌ Reading a file and manually listing what you observe
- ❌ Eyeballing diffs or outputs to check correctness
- ❌ Summarizing patterns from memory instead of computed results
- ❌ Repeating a manual analysis you've already done once before — script it
- ❌ Writing a script but not executing it ("this would output...")
- ❌ Placing a skill-specific script in the project root or a sibling skill's directory

### Script Standards
When you create a reusable analysis script:
- Name it descriptively: `analyze_<what>.py`, `validate_<what>.sh`
- Include a docstring explaining purpose, inputs, and expected output
- Accept arguments (file paths, thresholds) rather than hardcoding values
- Print structured output (JSON preferred) so future invocations can be parsed programmatically
- If the script validates or tests the skill, note this in the skill's SKILL.md under a `## Scripts` section
