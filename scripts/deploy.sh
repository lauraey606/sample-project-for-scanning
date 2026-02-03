#!/bin/bash
# ISSUE: No error handling, no environment checks

echo "Deploying to production..."
rsync -av . prod-server:/app
echo "Done!"
