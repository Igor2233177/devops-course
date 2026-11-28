#!/bin/bash

set -euo pipefail

# Directory to scan
DIRECTORY="/etc"

# Count regular files
COUNT=$(find "$DIRECTORY" -type f -printf '.' | wc -c)

# Display the result
echo "Number of regular files in $DIRECTORY: $COUNT"

