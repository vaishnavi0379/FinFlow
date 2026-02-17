#!/usr/bin/env python3
"""
Simple static server for the demo. Usage:

    python run.py           # serve on 0.0.0.0:8000
    python run.py --port 9000 --open  # serve on port 9000 and open admin page
"""
import http.server
import socketserver
import argparse
import webbrowser
import os


def main():
    parser = argparse.ArgumentParser(description='Serve the demo folder (admin/user/guest logins)')
    parser.add_argument('--host', default='0.0.0.0', help='Host to bind to (default: 0.0.0.0)')
    parser.add_argument('--port', type=int, default=8000, help='Port to serve on (default: 8000)')
    parser.add_argument('--open', action='store_true', help='Open the admin page in the default browser')
    args = parser.parse_args()

    # Serve from the script directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)

    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer((args.host, args.port), handler) as httpd:
        host_display = args.host if args.host != '0.0.0.0' else 'localhost'
        # Automatically open the admin login page by default
        url = f'http://{host_display}:{args.port}/admin_login.html'
        try:
            webbrowser.open(url)
            print(f'Opened {url} in default browser')
        except Exception:
            pass
        print(f'Serving HTTP on {args.host} port {args.port} (http://{host_display}:{args.port}/) ...')
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print('\nShutting down server')


if __name__ == '__main__':
    main()
