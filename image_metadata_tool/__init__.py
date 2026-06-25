"""
Orchestration Layer and Package Interface.
Ties structural, metadata, and quality analysis into a clean single-call API.
"""
import time
from pathlib import Path
from typing import List
from image_metadata_tool.models import ImageMetadata, AIMetadataInterface
from image_metadata_tool.filesystem import FilesystemAnalyzer
from image_metadata_tool.hashing import HashEngine
from image_metadata_tool.exif_reader import ExifToolReader
from image_metadata_tool.analyzer import StructuralAnalyzer
from image_metadata_tool.colors import ColorAnalyzer
from image_metadata_tool.quality import QualityAnalyzer
from image_metadata_tool.statistics import StatisticalAnalyzer
from image_metadata_tool.utils import AdvancedStructuralExtractor

__version__ = "1.0.0"

class ImageMetadataOrchestrator:
    def __init__(self):
        self.exif_reader = ExifToolReader()

    def process_image(self, file_path: Path) -> ImageMetadata:
        """
        Runs an image file through the full analytical pipeline.
        Catches exceptions internally to prevent batch processing crashes.
        """
        start_time = time.perf_counter()
        warnings_list: List[str] = []
        errors_list: List[str] = []

        # 1. System Storage Level Validation
        try:
            file_meta = FilesystemAnalyzer.analyze(file_path)
        except Exception as err:
            raise RuntimeError(f"Critical operational error accessing storage layers: {str(err)}")

        # 2. Cryptographic Integrity Validation
        try:
            hash_meta = HashEngine.calculate_hashes(file_path)
        except Exception as err:
            hash_meta = None
            errors_list.append(f"Hashing step failed: {str(err)}")

        # 3. ExifTool Subprocess Call
        embedded_meta = {}
        try:
            embedded_meta = self.exif_reader.extract_metadata(file_path)
            if "error" in embedded_meta:
                warnings_list.append(embedded_meta["error"])
        except Exception as err:
            warnings_list.append(f"ExifTool extraction encountered an error: {str(err)}")

        # 4. Matrix Loading & Analysis via OpenCV
        matrix = None
        structural_props = None
        color_meta = None
        quality_meta = None
        statistical_meta = None
        compression_meta = None
        transparency_meta = None

        try:
            matrix, structural_props = StructuralAnalyzer.probe_image(file_path)
            
            # Execute secondary analysis on valid numpy ndarrays
            color_meta = ColorAnalyzer.analyze(matrix, structural_props.has_alpha)
            quality_meta = QualityAnalyzer.analyze(matrix)
            statistical_meta = StatisticalAnalyzer.analyze(matrix)
            compression_meta = AdvancedStructuralExtractor.analyze_compression(file_path, matrix, file_meta.file_size_bytes)
            transparency_meta = AdvancedStructuralExtractor.analyze_transparency(matrix, structural_props.has_alpha)
            
        except Exception as err:
            errors_list.append(f"Computer Vision / Matrix computation failure: {str(err)}")

        duration = (time.perf_counter() - start_time) * 1000.0

        return ImageMetadata(
            file=file_meta,
            hashes=hash_meta,
            image=structural_props,
            colors=color_meta,
            quality=quality_meta,
            statistics=statistical_meta,
            compression=compression_meta,
            transparency=transparency_meta,
            embedded_metadata=embedded_meta,
            analysis=AIMetadataInterface(), # Pluggable interface placeholder
            warnings=warnings_list,
            errors=errors_list,
            processing_time_ms=round(duration, 2)
        )