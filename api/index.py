import sys
import os
import json
import urllib.parse

root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
app_dir = os.path.join(root_dir, "CareerCompass")
if app_dir not in sys.path:
    sys.path.insert(0, app_dir)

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
