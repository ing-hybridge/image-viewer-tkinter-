import os
from pathlib import Path
from typing import List, Optional

SUPPORTED = {'.png', '.jpg', '.jpeg', '.gif', '.bmp', '.webp'}

def list_images_in_folder(folder: str) -> List[Path]:
    p = Path(folder)
    if not p.exists() or not p.is_dir():
        return []
    imgs = [f for f in p.iterdir() if f.suffix.lower() in SUPPORTED]
    imgs.sort()
    return imgs