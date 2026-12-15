"""Serve the dashboard and print a clickable link.  Usage: python3 dashboard/serve.py [port]"""
import functools, http.server, os, socketserver, sys, threading, webbrowser

port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=root)
handler.extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".js": "text/javascript", ".mjs": "text/javascript"}
socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("127.0.0.1", port), handler) as srv:
    url = f"http://localhost:{port}/"
    print(f"\n  Dashboard running at:  {url}\n  (Ctrl+click the link, or it opens automatically. Press Ctrl+C to stop.)\n")
    threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
