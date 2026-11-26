import sys
import os

# Add CareerCompass directory to Python path
root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
app_dir = os.path.join(root_dir, "CareerCompass")
if app_dir not in sys.path:
    sys.path.insert(0, app_dir)

from app import app
