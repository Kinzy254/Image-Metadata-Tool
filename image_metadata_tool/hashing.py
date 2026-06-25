"""
Cryptographic Integrity Verification Engine & Perceptual Hashing System.
Computes deterministic crypto hashes alongside spatial and spectral perceptual fingerprints.
"""
import hashlib
import zlib
from pathlib import Path
from PIL import Image
import imagehash
from image_metadata_tool.models import HashMetadata

class HashEngine:
    @staticmethod
    def calculate_hashes(file_path: Path) -> HashMetadata:
        """
        Streams binary data blockwise to secure stateful hashing context components.
        Generates dHash, aHash, wHash via Pillow fallback layer.
        """
        md5_m = hashlib.md5()
        sha1_m = hashlib.sha1()
        sha256_m = hashlib.sha256()
        sha512_m = hashlib.sha512()
        crc_val = 0

        # Memory efficient 128KB chunk ingestion pipeline
        chunk_size = 128 * 1024
        with open(file_path, 'rb') as f:
            while chunk := f.read(chunk_size):
                md5_m.update(chunk)
                sha1_m.update(chunk)
                sha256_m.update(chunk)
                sha512_m.update(chunk)
                crc_val = zlib.crc32(chunk, crc_val)

        # Generate Perceptual Hashes
        try:
            with Image.open(file_path) as img:
                ahash = str(imagehash.average_hash(img))
                dhash = str(imagehash.difference_hash(img))
                whash = str(imagehash.whash(img))
                chash = str(imagehash.colorhash(img))
        except Exception:
            ahash = dhash = whash = chash = "FAILED_TO_COMPUTE_PERCEPTUAL_HASH"

        return HashMetadata(
            md5=md5_m.hexdigest(),
            sha1=sha1_m.hexdigest(),
            sha256=sha256_m.hexdigest(),
            sha512=sha512_m.hexdigest(),
            crc32=f"{crc_val & 0xFFFFFFFF:08x}",
            average_hash=ahash,
            difference_hash=dhash,
            wavelet_hash=whash,
            color_hash=chash
        )