import sys
import os

# Add CareerCompass to sys.path
current_dir = os.path.dirname(os.path.abspath(__file__))
candidates = [
    os.path.abspath(os.path.join(current_dir, "..", "..", "CareerCompass")),
    os.path.abspath(os.path.join(current_dir, "..", "..")),
]
for candidate in candidates:
    if os.path.isdir(candidate) and os.path.exists(os.path.join(candidate, "app.py")):
        if candidate not in sys.path:
            sys.path.insert(0, candidate)
        break

from app import app
import serverless_wsgi

def handler(event, context):
    return serverless_wsgi.handle_request(app, event, context)
