#!/usr/bin/env bash
# Print the total of the sample file.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -m worklog total samples/december.txt
