#!/usr/bin/env python3
"""
EdTech Data Cleaning Portal - Run Script

This script starts the Flask web application for the EdTech Data Cleaning Portal.

Usage:
    python run.py

Or directly:
    python web/app.py
"""

import os
import sys
import subprocess

def main():
    """Start the Flask application."""
    # Get the directory of this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    web_dir = os.path.join(script_dir, 'web')
    app_path = os.path.join(web_dir, 'app.py')

    # Check if app.py exists
    if not os.path.exists(app_path):
        print("Error: app.py not found in web directory")
        sys.exit(1)

    # Change to web directory and run the app
    print(" Starting EdTech Data Cleaning Portal...")
    print(" Open your browser to: http://127.0.0.1:5000")
    print(" Press Ctrl+C to stop the server")
    print("-" * 50)

    try:
        subprocess.run([sys.executable, app_path], cwd=web_dir, check=True)
    except KeyboardInterrupt:
        print("\n👋 Server stopped by user")
    except subprocess.CalledProcessError as e:
        print(f" Error running application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()