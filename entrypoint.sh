#!/bin/sh
set -e

# Start ClamAV Daemon
echo "Starting ClamAV Daemon..."
mkdir -p /var/run/clamav
chown clamav:clamav /var/run/clamav
clamd

# Wait for the daemon to be ready (optional but good practice)
# We can just sleep for a few seconds or loop checking the socket
echo "Waiting for ClamAV Daemon to be ready..."
sleep 5

# Run the scanner
echo "Starting Scanner..."
exec python scanner.py "$@"
