#!/usr/bin/env bash

#
# Package the Chezmoi documentation usiong Repomix (https://github.com/yamadashy/repomix)
#

npx --yes repomix@latest --style markdown --compress \
  --include "**/docs/reference/**/*.md,**docs/user-guide/**/*.md,**/README.md" \
  --output chezmoi-documentation.md \
  --no-security-check \
  --remote twpayne/chezmoi
