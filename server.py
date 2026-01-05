#!/usr/bin/env python3
"""
Simple HTTP server for serving the portfolio projects.
Run with: python3 server.py
"""

import http.server
import socketserver
import os
import webbrowser
from pathlib import Path

PORT = 8000

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Add CORS headers if needed
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        self.send_header('Access-Control-Allow-Origin', '*')
        super().end_headers()

    def log_message(self, format, *args):
        # Custom log format
        print(f"[{self.log_date_time_string()}] {format % args}")

def main():
    # Change to the script directory
    os.chdir(Path(__file__).parent)
    
    Handler = MyHTTPRequestHandler
    
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"\n{'='*60}")
        print(f"🚀 Servidor iniciado en http://localhost:{PORT}")
        print(f"{'='*60}")
        print(f"\n📁 Directorio: {os.getcwd()}")
        print(f"\n✨ Proyectos disponibles:")
        print(f"   • http://localhost:{PORT}/")
        print(f"   • http://localhost:{PORT}/project1/")
        print(f"   • http://localhost:{PORT}/project2/")
        print(f"   • http://localhost:{PORT}/project3/")
        print(f"   • http://localhost:{PORT}/project4/")
        print(f"   • http://localhost:{PORT}/project5/")
        print(f"\n💡 Presiona Ctrl+C para detener el servidor\n")
        print(f"{'='*60}\n")
        
        # Try to open browser automatically
        try:
            webbrowser.open(f'http://localhost:{PORT}')
        except:
            pass
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n🛑 Servidor detenido.")
            httpd.shutdown()

if __name__ == "__main__":
    main()

