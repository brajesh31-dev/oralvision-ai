#!/usr/bin/env python3
"""Serve the archived interface on loopback for local reference."""
from src.frontend.app import app


if __name__ == "__main__":
    app.run(debug=False, host="127.0.0.1", port=5001)
