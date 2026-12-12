#!/usr/bin/env bash
# Create a new project folder from the template.
# Usage: ./scripts/new-project.sh 05-my-project "My Project"
set -euo pipefail

if [ "$#" -ne 2 ]; then
  echo "Usage: $0 <folder-name> \"<Project Title>\"" >&2
  exit 1
fi

folder="$1"
title="$2"
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
target="$root/projects/$folder"

if [ -e "$target" ]; then
  echo "Error: $target already exists." >&2
  exit 1
fi

mkdir -p "$target/src" "$target/tests" "$target/data"
touch "$target/src/.gitkeep" "$target/tests/.gitkeep" "$target/data/.gitkeep"
sed "s/{{TITLE}}/$title/g" "$root/templates/PROJECT_README.md" > "$target/README.md"

echo "Created projects/$folder"
echo "Next: fill in projects/$folder/README.md and add a row to the table in README.md"
