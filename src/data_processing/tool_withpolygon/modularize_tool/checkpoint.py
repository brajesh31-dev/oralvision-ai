"""Load only an approved, verified, local annotation checkpoint."""
import hashlib
import hmac
import re
from collections.abc import Mapping
from pathlib import Path
from tempfile import SpooledTemporaryFile

MAX_CHECKPOINT_SIZE = 512 * 1024 * 1024


def load_verified_state(path, expected_sha256, loader):
    """Verify the exact bytes before delegating to a tensor-only loader."""
    if not isinstance(expected_sha256, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", expected_sha256):
        raise ValueError("Set ORALVISION_ANNOTATION_SHA256 to an independently approved checkpoint digest.")
    source = Path(path)
    if not source.is_file() or source.stat().st_size > MAX_CHECKPOINT_SIZE:
        raise ValueError("The approved local checkpoint is absent or exceeds the supported size.")
    digest = hashlib.sha256()
    size = 0
    with source.open("rb") as stream, SpooledTemporaryFile(max_size=8 * 1024 * 1024) as checked:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            size += len(chunk)
            if size > MAX_CHECKPOINT_SIZE:
                raise ValueError("The approved local checkpoint exceeds the supported size.")
            digest.update(chunk)
            checked.write(chunk)
        if not hmac.compare_digest(digest.hexdigest(), expected_sha256.lower()):
            raise ValueError("The checkpoint does not match the approved digest.")
        checked.seek(0)
        checkpoint = loader(checked, map_location="cpu", weights_only=True)
    if not isinstance(checkpoint, Mapping):
        raise ValueError("Expected a tensor state dictionary.")
    state = checkpoint.get("model_state_dict", checkpoint)
    if not isinstance(state, Mapping) or not state:
        raise ValueError("Expected a nonempty tensor state dictionary.")
    return state
