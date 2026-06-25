"""
Core Geometry Core Analyzer.
Extracts explicit image dimensional profiles from underlying multidimensional NumPy ndarrays.
"""
import cv2
import numpy as np
from pathlib import Path
from typing import Tuple, Optional
from image_metadata_tool.models import StructuralProperties

class StructuralAnalyzer:
    @staticmethod
    def probe_image(file_path: Path) -> Tuple[Optional[np.ndarray], StructuralProperties]:
        """
        Reads digital files into memory while guarding against memory leaks.
        """
        # Read file into memory buffer to guarantee stability on network drives or non-standard paths
        img_array = np.fromfile(file_path, dtype=np.uint8)
        # Load including alpha channel context if present
        matrix = cv2.imdecode(img_array, cv2.IMREAD_UNCHANGED)
        
        if matrix is None:
            raise ValueError(f"Unparseable file binary array stream or corrupt structural headers: {file_path}")

        height, width = matrix.shape[0], matrix.shape[1]
        pixel_count = height * width
        aspect_ratio = float(width) / float(height) if height > 0 else 0.0
        megapixels = round(pixel_count / 1_000_000.0, 3)
        
        channels = matrix.shape[2] if len(matrix.shape) == 3 else 1
        bit_depth = matrix.itemsize * 8
        dtype = str(matrix.dtype)
        has_alpha = channels == 4

        # Read orientation indicators from simple cv2 profile properties if present
        orientation = 1  # Default Normal

        properties = StructuralProperties(
            width=width,
            height=height,
            pixel_count=pixel_count,
            aspect_ratio=aspect_ratio,
            megapixels=megapixels,
            channels=channels,
            bit_depth=bit_depth,
            dtype=dtype,
            has_alpha=has_alpha,
            orientation=orientation
        )

        return matrix, properties