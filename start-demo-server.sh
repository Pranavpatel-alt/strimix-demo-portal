#!/bin/bash
# Start Demo Portal Server

echo "Starting Demo Portal Server..."
echo ""

# Check if Python 3 is available
if command -v python3 &> /dev/null; then
    echo "Using Python 3..."
    python3 demo-portal-server.py
elif command -v node &> /dev/null; then
    echo "Using Node.js..."
    node demo-portal-server.js
else
    echo "ERROR: Neither Python 3 nor Node.js is installed!"
    echo "Please install Python 3 or Node.js to run the demo server."
    exit 1
fi
