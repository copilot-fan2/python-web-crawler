from io import BytesIO
from typing import Any, Dict, Optional

from PIL import Image, ExifTags


def _exif_to_dict(exif: Dict[int, Any]) -> Dict[str, Any]:
    result: Dict[str, Any] = {}
    if not exif:
        return result
    for tag_id, value in exif.items():
        tag = ExifTags.TAGS.get(tag_id, tag_id)
        if isinstance(value, bytes):
            try:
                value = value.decode(errors="ignore")
            except Exception:
                pass
        result[tag] = value
    return result


def read_image_metadata_from_bytes(data: bytes) -> Dict[str, Any]:
    """
    Read image metadata from raw bytes and return a dictionary with:
      - format, mode, size, info (Pillow info dict), exif (mapped tags)
    """
    with Image.open(BytesIO(data)) as img:
        info = dict(img.info or {})
        exif: Optional[Dict[str, Any]] = None

        # Pillow 7+ has getexif()
        try:
            if hasattr(img, "getexif"):
                raw = img.getexif()
                if raw:
                    exif = _exif_to_dict(dict(raw))
            else:
                raw = img._getexif()  # type: ignore[attr-defined]
                if raw:
                    exif = _exif_to_dict(raw)
        except Exception:
            exif = None

        return {
            "format": img.format,
            "mode": img.mode,
            "size": img.size,  # (width, height)
            "info": info,
            "exif": exif,
        }


def read_image_metadata(path: str) -> Dict[str, Any]:
    """Read image metadata from a filesystem path."""
    with open(path, "rb") as f:
        return read_image_metadata_from_bytes(f.read())