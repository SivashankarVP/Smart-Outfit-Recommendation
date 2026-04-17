from pathlib import Path

# Base directory (where manage.py is located)
BASE_DIR = Path(__file__).resolve().parent.parent

# -------------------------------------------------------------------
# ⚙️ Static Files Settings (CSS, JS, Images, etc.)
# -------------------------------------------------------------------

# URL prefix for static files
STATIC_URL = '/static/'

# Directories Django will search for static files (during development)
STATICFILES_DIRS = [
    BASE_DIR / "fitter" / "static",  # ✅ Your app's static folder (CSS, JS)
]

# Directory for collected static files (used when you run collectstatic)
STATIC_ROOT = BASE_DIR / "staticfiles"
