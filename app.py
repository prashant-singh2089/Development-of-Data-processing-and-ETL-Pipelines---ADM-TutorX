import os
import sys

# Ensure the web directory is on the import path so the Flask app can be loaded
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WEB_DIR = os.path.join(BASE_DIR, 'web')
sys.path.insert(0, WEB_DIR)

from app import app

if __name__ == '__main__':
    app.run(debug=True)
