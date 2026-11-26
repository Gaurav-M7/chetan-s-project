import sys
import os
import urllib.parse

# Add CareerCompass directory to Python path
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

class VercelPathMiddleware:
    """
    Normalizes WSGI PATH_INFO on Vercel so routes match accurately.
    Reads __vercel_path forwarded from vercel.json rewrite rule and
    ensures Flask's router dispatches to the correct route.
    """
    def __init__(self, wsgi_app):
        self.wsgi_app = wsgi_app

    def __call__(self, environ, start_response):
        qs = environ.get("QUERY_STRING", "")
        if "__vercel_path=" in qs:
            params = urllib.parse.parse_qs(qs)
            vpath = params.pop("__vercel_path", [None])[0]
            if vpath:
                if not vpath.startswith("/"):
                    vpath = "/" + vpath
                if "?" in vpath:
                    vpath, _ = vpath.split("?", 1)
                environ["PATH_INFO"] = vpath
                environ["QUERY_STRING"] = urllib.parse.urlencode(params, doseq=True)

        matched_path = (
            environ.get("HTTP_X_MATCHED_PATH")
            or environ.get("HTTP_X_FORWARDED_URI")
            or environ.get("HTTP_X_VERCEL_MATCHED_PATH")
        )
        if matched_path and not matched_path.startswith("/api/index"):
            if "?" in matched_path:
                matched_path, _ = matched_path.split("?", 1)
            environ["PATH_INFO"] = matched_path

        path = environ.get("PATH_INFO", "")
        if path in ["/api/index", "/api/index/", "/api", "/api/"]:
            environ["PATH_INFO"] = "/"
        elif path.startswith("/api/index/"):
            environ["PATH_INFO"] = path[len("/api/index"):]

        return self.wsgi_app(environ, start_response)

app.wsgi_app = VercelPathMiddleware(app.wsgi_app)
