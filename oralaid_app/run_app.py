#!/usr/bin/env python3
"""Compatibility launcher for the archived local Flask environment."""
from app import app


if __name__ == "__main__":
    app.run(debug=False, host="127.0.0.1", port=5000)
