"""A very small Flask application.

The code is kept simple on purpose: this lab is about CI/CD (Git -> Jenkins -> Test -> Docker),
not about Python programming.
"""
import html
import socket

from flask import Flask

app = Flask(__name__)

# TODO (Mission 4): change this message to your own short message.
# Then update test_home_page in tests/test_app.py so it checks your new message.
MESSAGE = "Hello from the CI/CD Flask Lab!"


@app.route("/")
def home():
    # html.escape shows the message as text, even if it contains HTML characters.
    return f"""<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>CI/CD Flask Lab</title>
<style>body{{font-family:system-ui,sans-serif;max-width:650px;margin:80px auto;padding:24px;line-height:1.6;background:#f4f7fa;color:#17324d}}main{{background:white;padding:32px;border-radius:12px}}code{{background:#eef2f6;padding:2px 6px;border-radius:4px}}</style></head>
<body><main><h1>CI/CD Flask Lab</h1><p>{html.escape(MESSAGE)}</p>
<p>App status: running in <code>{html.escape(socket.gethostname())}</code></p>
<p><a href="/health">Check health</a></p></main></body>
</html>"""


@app.route("/health")
def health():
    """Used by the tests (and by real systems) to check that the application is alive."""
    return {"status": "ok"}


if __name__ == "__main__":
    # 0.0.0.0 makes the app reachable from outside a Docker container.
    app.run(host="0.0.0.0", port=5000)
