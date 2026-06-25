"""
Robust Verification Testing Ground.
Uses Mock injection layers to validate asset processing pipelines without relying on real local files.
"""
import unittest
from unittest.mock import MagicMock, patch
from pathlib import Path
import numpy as np
from image_metadata_tool import ImageMetadataOrchestrator
from image_metadata_tool.models import ImageMetadata

class TestImageMetadataOrchestratorPipeline(unittest.TestCase):
    def setUp(self):
        self.orchestrator = ImageMetadataOrchestrator()
        self.mock_file = Path("/tmp/mock_asset_image.jpg")

    @patch('image_metadata_tool.filesystem.FilesystemAnalyzer.analyze')
    @patch('image_metadata_tool.hashing.HashEngine.calculate_hashes')
    @patch('image_metadata_tool.exif_reader.ExifToolReader.extract_metadata')
    @patch('image_metadata_tool.analyzer.StructuralAnalyzer.probe_image')
    def test_pipeline_execution_flow(self, mock_probe, mock_exif, mock_hash, mock_fs):
        """
        Validates pipeline integrity by mocking internal system layers.
        """
        # Mocking OS file metadata definitions
        mock_fs.return_value = MagicMock(filename="mock_asset_image.jpg", file_size_bytes=500000)
        mock_hash.return_value = MagicMock(md5="fake_md5", sha256="fake_sha256")
        mock_exif.return_value = {"EXIF:Model": "Mock Camera System", "EXIF:Software": "v1.0.0"}
        
        # Simulating a mock 3-channel (BGR) CV2 matrix image array configuration
        fake_matrix = np.zeros((100, 100, 3), dtype=np.uint8)
        mock_structural_props = MagicMock(width=100, height=100, pixel_count=10000, has_alpha=False)
        mock_probe.return_value = (fake_matrix, mock_structural_props)

        # Run pipeline iteration execution over mock structures
        payload = self.orchestrator.process_image(self.mock_file)

        self.assertIsInstance(payload, ImageMetadata)
        self.assertEqual(payload.file.filename, "mock_asset_image.jpg")
        self.assertEqual(payload.hashes.md5, "fake_md5")
        self.assertEqual(payload.embedded_metadata["EXIF:Model"], "Mock Camera System")
        self.assertNotEqual(payload.quality.brightness, None)
        self.assertFalse(payload.errors)

if __name__ == '__main__':
    unittest.main()