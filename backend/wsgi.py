"""
WSGI/ASGI wrapper for Render deployment

Use this file in Render when root directory is ./backend

Build command: pip install -r ../requirements.txt
Start command: gunicorn wsgi:app
"""

import sys
import os

# Add parent directory to Python path so imports work correctly
backend_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(backend_dir)

if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Now import the FastAPI app
from main import app

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
