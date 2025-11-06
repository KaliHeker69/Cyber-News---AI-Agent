#!/bin/bash
# Wrapper script to ensure Python 3 is used

if command -v python3 &> /dev/null; then
    python3 agent.py "$@"
elif command -v python &> /dev/null; then
    # Check if python is Python 3
    if python -c "import sys; sys.exit(0 if sys.version_info >= (3, 6) else 1)" &> /dev/null; then
        python agent.py "$@"
    else
        echo "❌ Python 3.6 or higher is required"
        echo "Please install Python 3 or use: python3 agent.py"
        exit 1
    fi
else
    echo "❌ Python not found"
    echo "Please install Python 3.6 or higher"
    exit 1
fi
