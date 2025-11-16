import base64
from pathlib import Path

# Handles playing the mp3 files
def file_to_base64(path):
    return base64.b64encode(Path(path).read_bytes()).decode()
