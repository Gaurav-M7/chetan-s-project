import sys
import os
from urllib.parse import parse_qs, urlencode

root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
app_dir = os.path.join(root_dir, "CareerCompass")
if app_dir not in sys.path:
    sys.path.insert(0, app_dir)

from app import app

class VercelPathFixMiddleware:
    """
    WSGI middleware to ensure Flask routes receive the real requested subpath on Vercel.
    Fixes Vercel rewriting all requests to /api/index which caused 404 on all pages and buttons.
    """
    def __init__(self, wsgi_app):
        self.wsgi_app = wsgi_app

    def __call__(self, environ, start_response):
        qs = environ.get("QUERY_STRING", "")
        if "__vercel_path=" in qs:
            params = parse_qs(qs, keep_blank_values=True)
            if "__vercel_path" in params:
                real_path = params.pop("__vercel_path")[0]
                if real_path:
                    environ["PATH_INFO"] = real_path
                clean_qs = urlencode([(k, v) for k, vs in params.items() for v in vs])
                environ["QUERY_STRING"] = clean_qs
        elif environ.get("PATH_INFO") in ("/api/index", "/api/index.py", "/api", "/api/"):
            matched = environ.get("HTTP_X_MATCHED_PATH") or environ.get("HTTP_X_FORWARDED_URI")
            if matched and not matched.startswith("/api/index"):
                environ["PATH_INFO"] = matched.split("?")[0]
            else:
                environ["PATH_INFO"] = "/"

        return self.wsgi_app(environ, start_response)

app.wsgi_app = VercelPathFixMiddleware(app.wsgi_app)
