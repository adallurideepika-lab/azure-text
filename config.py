import os
from dotenv import load_dotenv

load_dotenv()

AZURE_LANGUAGE_ENDPOINT = os.environ.get("AZURE_LANGUAGE_ENDPOINT")
AZURE_LANGUAGE_KEY = os.environ.get("AZURE_LANGUAGE_KEY")

if not AZURE_LANGUAGE_ENDPOINT or not AZURE_LANGUAGE_KEY:
    raise RuntimeError(
        "Missing AZURE_LANGUAGE_ENDPOINT or AZURE_LANGUAGE_KEY. "
        "Set them in a .env file (local) or App Settings (Azure)."
    )