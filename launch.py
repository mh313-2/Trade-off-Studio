#!/usr/bin/env python3
"""Serve the static app only on the local loopback interface."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from pathlib import Path
import webbrowser
import sys
root = Path(__file__).resolve().parent
port = 8765
try:
    server = ThreadingHTTPServer(('127.0.0.1', port), partial(SimpleHTTPRequestHandler, directory=str(root)))
except OSError as exc:
    sys.exit(f'Cannot start on port {port}: {exc}. Close the other server and try again.')
url = f'http://127.0.0.1:{port}/'
print(f'Trade-off Studio: {url}\nKeep this window open while serving the app. Ctrl+C to stop.', flush=True)
webbrowser.open(url)
try: server.serve_forever()
except KeyboardInterrupt: pass
finally: server.server_close()
