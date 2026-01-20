#!/bin/sh
# Git Pre-Commit Hook to scan for secrets
# Tries to run with python3, falls back to python if not found

if command -v python3 >/dev/null 2>&1; then
    PYTHON_EXEC=python3
else
    PYTHON_EXEC=python
fi

# Get the directory where this hook script is located (.git/hooks)
HOOK_DIR=$(dirname "$0")

echo "Running secret scanner..."
# Run the scanner script located in the same directory as the hook
$PYTHON_EXEC "$HOOK_DIR/scanner.py"

EXIT_CODE=$?

if [ $EXIT_CODE -ne 0 ]; then
    echo "Commit aborted explicitly due to secrets found."
    exit 1
fi

exit 0
