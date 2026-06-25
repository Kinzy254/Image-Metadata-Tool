"""
Image Processing Analysis Utilities.
Extracts compression algorithms, structures, and alpha transparencies.
"""
import cv2
import numpy as np
from pathlib import Path
from typing import Tuple
from image_metadata_tool.models import CompressionMetadata, TransparencyMetadata

class AdvancedStructuralExtractor:
    @staticmethod
    def analyze_compression(file_path: Path, matrix: np.ndarray, file_size: int) -> CompressionMetadata:
        """
        Evaluates compression efficiency based on file headers and data structures.
        """
        ext = file_path.suffix.lower()
        is_lossless = ext in ['.png', '.tiff', '.bmp']
        is_progressive = False
        jpeg_quality = None

        # Check for progressive framing in JPEG headers
        if ext in ['.jpg', '.jpeg']:
            try:
                with open(file_path, 'rb') as f:
                    data = f.read()
                    # SOF2 Marker signifies Progressive JPEG encoding profiles
                    is_progressive = b'\xff\xc2' in data
            except Exception:
                pass

        # Calculate memory footprint versus storage footprint
        uncompressed_bytes = matrix.nbytes
        compression_ratio = float(uncompressed_bytes) / float(file_size) if file_size > 0 else 0.0

        return CompressionMetadata(
            compression_type=ext.replace('.', '').upper(),
            compression_ratio=compression_ratio,
            jpeg_quality_estimate=jpeg_quality,
            is_progressive=is_progressive,
            is_lossless=is_lossless,
            dpi_horizontal=72.0,  # Fallback constants
            dpi_vertical=72.0,
            has_embedded_thumbnail=False
        )

    @staticmethod
    def analyze_transparency(matrix: np.ndarray, has_alpha: bool) -> TransparencyMetadata:
        """
        Calculates alpha channel distribution and transparent pixel coverage.
        """
        if not has_alpha or matrix.shape[2] != 4:
            return TransparencyMetadata(False, 0.0, 100.0, 0)

        alpha_channel = matrix[:, :, 3]
        total_pixels = alpha_channel.size
        
        fully_transparent = int(np.sum(alpha_channel == 0))
        fully_opaque = int(np.sum(alpha_channel == 255))
        
        pct_transparent = (fully_transparent / total_pixels) * 100.0
        pct_opaque = (fully_opaque / total_pixels) * 100.0

        return TransparencyMetadata(
            alpha_channel_present=True,
            percentage_transparent=pct_transparent,
            percentage_opaque=pct_opaque,
            fully_transparent_pixels=fully_transparent
        )