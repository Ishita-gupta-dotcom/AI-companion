#!/usr/bin/env python3
"""
Simple HTTP server for AI Companion App
Serves all HTML files and handles routing
"""

import http.server
import socketserver
import os
import webbrowser
from urllib.parse import urlparse, parse_qs

class AICompanionHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # Parse the URL
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        # Route to appropriate page
        if path == '/' or path == '/index.html':
            self.serve_file('index.html')
        elif path == '/onboarding':
            self.serve_file('onboarding.html')
        elif path == '/chat':
            self.serve_file('chat.html')
        elif path == '/community':
            self.serve_file('community.html')
        else:
            # Try to serve the file directly
            super().do_GET()
    
    def serve_file(self, filename):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()
            
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(content.encode('utf-8'))
        except FileNotFoundError:
            self.send_error(404, f"File {filename} not found")
        except Exception as e:
            self.send_error(500, f"Error serving {filename}: {str(e)}")

def start_server(port=8080):
    """Start the HTTP server"""
    try:
        with socketserver.TCPServer(("", port), AICompanionHandler) as httpd:
            print(f"🤖 AI Companion App Server")
            print(f"📱 Server running at: http://localhost:{port}")
            print(f"🌐 Network access: http://0.0.0.0:{port}")
            print(f"📁 Serving files from: {os.getcwd()}")
            print(f"🛑 Press Ctrl+C to stop the server")
            print(f"\n🎯 Available Pages:")
            print(f"   • Home: http://localhost:{port}/")
            print(f"   • Onboarding: http://localhost:{port}/onboarding")
            print(f"   • Chat: http://localhost:{port}/chat")
            print(f"   • Community: http://localhost:{port}/community")
            print(f"\n🚀 Opening browser...")
            
            # Open browser automatically
            webbrowser.open(f'http://localhost:{port}')
            
            # Start serving
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print(f"\n👋 Server stopped. Thanks for using AI Companion App!")
    except OSError as e:
        if "Address already in use" in str(e):
            print(f"❌ Port {port} is already in use. Trying port {port + 1}...")
            start_server(port + 1)
        else:
            print(f"❌ Error starting server: {e}")

if __name__ == "__main__":
    start_server()
