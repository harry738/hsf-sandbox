#!/usr/bin/env bash
# The project's fast checks: what CI runs and what the factory's gate runs.
set -euo pipefail
python -m unittest discover -s tests -t . -v
