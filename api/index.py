import sys
import os
import serverless_wsgi

# Ensure the project root directory is in sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import app

def handler(event, context):
    if "path" in event:
        p = event["path"]
        for prefix in ["/.netlify/functions/index", "/.netlify/functions/api", "/api/index", "/api"]:
            if p.startswith(prefix):
                p = p[len(prefix):]
                break
        if not p:
            p = "/"
        event["path"] = p

    return serverless_wsgi.handle_request(app, event, context)
