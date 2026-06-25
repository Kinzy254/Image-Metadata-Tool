"""
Unified Dataclass Modeling Layer.
Defines explicit structural data transfer objects (DTO) with complete type validation.
"""
from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional

@dataclass(frozen=True)
class FileMetadata:
    filename: str
    extension: str
    absolute_path: str
    parent_directory: str
    mime_type: str
    file_size_bytes: int
    allocated_size_bytes: int
    created_time: float
    modified_time: float
    accessed_time: float
    permissions: str
    owner: str

@dataclass(frozen=True)
class HashMetadata:
    md5: str
    sha1: str
    sha256: str
    sha512: str
    crc32: str
    average_hash: str
    difference_hash: str
    wavelet_hash: str
    color_hash: str

@dataclass(frozen=True)
class StructuralProperties:
    width: int
    height: int
    pixel_count: int
    aspect_ratio: float
    megapixels: float
    channels: int
    bit_depth: int
    dtype: str
    has_alpha: bool
    orientation: int

@dataclass(frozen=True)
class ColorMetadata:
    average_rgb: List[float]
    average_hsv: List[float]
    average_lab: List[float]
    median_color: List[int]
    min_color: List[int]
    max_color: List[int]
    dominant_colors_kmeans: List[List[int]]
    colorfulness_metric: float
    color_entropy: float
    color_variance: List[float]

@dataclass(frozen=True)
class QualityMetrics:
    brightness: float
    contrast: float
    sharpness_laplacian: float
    blur_score: float
    noise_estimate_sigma: float
    dynamic_range_db: float
    entropy: float
    edge_density: float
    gradient_magnitude_mean: float
    snr_db: float

@dataclass(frozen=True)
class StatisticalMetadata:
    mean: float
    median: float
    variance: float
    standard_deviation: float
    skewness: float
    kurtosis: float
    percentiles: Dict[str, float]

@dataclass(frozen=True)
class CompressionMetadata:
    compression_type: str
    compression_ratio: float
    jpeg_quality_estimate: Optional[int]
    is_progressive: bool
    is_lossless: bool
    dpi_horizontal: float
    dpi_vertical: float
    has_embedded_thumbnail: bool

@dataclass(frozen=True)
class TransparencyMetadata:
    alpha_channel_present: bool
    percentage_transparent: float
    percentage_opaque: float
    fully_transparent_pixels: int

@dataclass(frozen=True)
class AIMetadataInterface:
    scene_classification_placeholder: Optional[Dict[str, float]] = None
    object_detection_placeholder: Optional[List[Dict[str, Any]]] = None
    face_count_placeholder: Optional[int] = None
    ocr_text_placeholder: Optional[str] = None

@dataclass
class ImageMetadata:
    file: FileMetadata
    hashes: HashMetadata
    image: StructuralProperties
    colors: ColorMetadata
    quality: QualityMetrics
    statistics: StatisticalMetadata
    compression: CompressionMetadata
    transparency: TransparencyMetadata
    embedded_metadata: Dict[str, Any]
    analysis: AIMetadataInterface
    warnings: List[str] = field(default_factory=list)
    errors: List[str] = field(default_factory=list)
    processing_time_ms: float = 0.0

    