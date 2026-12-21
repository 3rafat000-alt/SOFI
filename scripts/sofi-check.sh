#!/bin/sh
set -eu
python -m compileall -q sofi tests
python -m unittest discover -s tests -v
python scripts/validate_institution.py
