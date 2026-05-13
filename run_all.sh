#!/bin/bash
# Run every demo query from the video, one after the other.
#
# Usage:
#   bash run_all.sh
#
# Assumes you have a .venv in this directory with the dependencies installed.
# If you're using a different Python, set PYTHON to your interpreter, e.g.:
#   PYTHON=python3 bash run_all.sh

set -e

PYTHON="${PYTHON:-.venv/bin/python}"

echo "=== DEMO 1: Single tool ==="
$PYTHON demo1.py

echo ""
echo "=== DEMO 2: Letter count ==="
$PYTHON demo2.py "How many letters are in the word 'celebration'?"

echo ""
echo "=== DEMO 2: Weather ==="
$PYTHON demo2.py "What's the weather in Miami, Florida?"

echo ""
echo "=== DEMO 2: Multi-tool chaining ==="
$PYTHON demo2.py "What's 7 plus 6, and how many letters are in the word 'forty-two'?"

echo ""
echo "=== DEMO 3: Hooks - multi-tool ==="
$PYTHON demo3.py "What's 7 plus 6, and how many letters are in the word 'forty-two'?"

echo ""
echo "=== DEMO 3: Hooks - ambiguous ==="
$PYTHON demo3.py "Is the word 'forty-two' longer than the number forty-two?"

echo ""
echo "=== DEMO 4: Orchestrator - math ==="
$PYTHON demo4.py "Can you help me solve 15% of 240?"

echo ""
echo "=== DEMO 4: Orchestrator - writing ==="
$PYTHON demo4.py "How do I fix this sentence: 'The meeting was attended by me and her went to lunch after'"
