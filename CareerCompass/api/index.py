import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
candidates = [
    os.path.abspath(os.path.join(current_dir, "..")),
    os.path.abspath(os.path.join(current_dir, "..", "..")),
]
for candidate in candidates:
    if os.path.isdir(candidate) and os.path.exists(os.path.join(candidate, "app.py")):
        if candidate not in sys.path:
            sys.path.insert(0, candidate)
        break

from app import app

@app.route("/_diag")
def _diag():
    from flask import request, jsonify
    return jsonify({
        "path": request.path,
        "environ_PATH_INFO": request.environ.get("PATH_INFO"),
        "environ_QUERY_STRING": request.environ.get("QUERY_STRING"),
        "HTTP_X_MATCHED_PATH": request.environ.get("HTTP_X_MATCHED_PATH"),
        "HTTP_X_FORWARDED_URI": request.environ.get("HTTP_X_FORWARDED_URI"),
        "headers": dict(request.headers)
    })
