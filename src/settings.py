import os

from dotenv import load_dotenv

load_dotenv()

PEXELS_API_KEY = os.getenv(
    "PEXELS_API_KEY"
)

MAX_MEDIA_ITEMS = int(
    os.getenv(
        "MAX_MEDIA_ITEMS",
        5
    )
)

INPUT_SCRIPT = os.getenv(
    "INPUT_SCRIPT"
)

OUTPUT_FOLDER = os.getenv(
    "OUTPUT_FOLDER"
)

HISTORY_FILE = os.getenv(
    "HISTORY_FILE"
)