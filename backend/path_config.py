#!/usr/bin/env python3
"""
Path configuration for Render deployment

When Render sets root to "./backend", we need to adjust sys.path
so that imports like "from backend.config import settings" work.

This module should be imported in main.py before any other imports.
"""

import sys
import os

# Get the directory where this file is located (the backend directory)
backend_dir = os.path.dirname(os.path.abspath(__file__))

# Get the parent directory (the project root)
project_root = os.path.dirname(backend_dir)

# Add project root to sys.path so "from backend.x import y" works
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Also ensure current backend dir is in path
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

print(f"✅ Path configured: sys.path includes {project_root}")
