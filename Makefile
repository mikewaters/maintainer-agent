SKILL_DIR := .claude/skills
PACKAGER := $(SKILL_DIR)/skill-creator/scripts/package_skill.py

.PHONY: package-chezmoi-drift

package-chezmoi-drift:
	cd $(SKILL_DIR)/skill-creator/scripts && uv run --with pyyaml $(CURDIR)/$(PACKAGER) $(CURDIR)/$(SKILL_DIR)/chezmoi-drift $(CURDIR)
