"""Vercel serverless entrypoint.

Vercel imports this module and serves the Flask app as a WSGI application;
nothing here runs a development server.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app  # noqa: E402

app = create_app()
