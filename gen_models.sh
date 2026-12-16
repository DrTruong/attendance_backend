#!/usr/bin/env bash

# Generate SQLAlchemy models from the existing PostgreSQL database.
# Run this script from anywhere inside the project; it locates the project root
# by looking for the .env file.

set -euo pipefail

# Find project root (directory containing this script's parent .env).
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$SCRIPT_DIR"

if [[ ! -f "$PROJECT_ROOT/.env" ]]; then
    echo "Error: Cannot find .env at: $PROJECT_ROOT/.env"
    echo "Place this script in your project root, beside .env, then run it again."
    exit 1
fi

cd "$PROJECT_ROOT"

# Load DATABASE_URL from .env.
DATABASE_URL=$(grep '^DATABASE_URL=' .env | head -n 1 | cut -d '=' -f 2- | tr -d '"' | tr -d "'")

if [[ -z "${DATABASE_URL:-}" ]]; then
    echo "Error: DATABASE_URL is not set in .env"
    exit 1
fi

# Activate the project's virtual environment when it exists.
if [[ -f ".venv/bin/activate" ]]; then
    # shellcheck disable=SC1091
    source ".venv/bin/activate"
fi

if ! command -v sqlacodegen >/dev/null 2>&1; then
    echo "Error: sqlacodegen is not installed in the current Python environment."
    echo "Install it with: pip install sqlacodegen"
    exit 1
fi

OUTPUT_FILE="src/infrastructure/persistence/models/generated_models.py"
mkdir -p "$(dirname "$OUTPUT_FILE")"

echo "Generating SQLAlchemy models..."
sqlacodegen "$DATABASE_URL" --outfile "$OUTPUT_FILE"

echo "Done: $OUTPUT_FILE"
