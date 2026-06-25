# IMAGE METADATA TOOL

A production-grade, highly parallelized, type-safe Python package designed to extract raw embedded metadata signatures (via Phil Harvey's ExifTool) while concurrently generating advanced structural, statistical, and computer vision analytics from image matrices (via OpenCV and NumPy).

This tool combines file system attributes, cryptographic tracking, perceptual hashing, and deep array-level color/quality analysis into a unified data engineering pipeline suitable for Digital Asset Management (DAM), ML training pipelines, and forensic auditing.

---

## 🏗️ Architectural Topology

The framework leverages a decoupled pipe pattern to pass asset descriptors through specialized feature processors, combining system telemetry with raw mathematical matrix abstractions before delivering a unified dataclass structure.

```text

                 ┌──────────────────────────────────────────────┐
                 │          ImageMetadataOrchestrator           │
                 └──────────────────────┬───────────────────────┘
                                        │
     ┌──────────────────────────────────┼──────────────────────────────────┐
     ▼                                  ▼                                  ▼
┌─────────────────┐                ┌─────────────────┐                ┌─────────────────┐
│  Filesystem &   │                │    ExifTool     │                │  OpenCV/NumPy   │
│  Crypto Hashes  │                │ Subprocess Pipe │                │ Analytics Matrix│
└────────┬────────┘                └────────┬────────┘                └────────┬────────┘
│                                  │                                  │
│ - OS Stat Call Attributes        │ - EXIF / IPTC / XMP              │ - Dominant Colors
│ - Blockwise Cryptographic MD5    │ - Vendor MakerNotes              │ - Laplacian Sharpness
│ - Perceptual dHash/aHash/wHash   │ - ICC Color Profile              │ - Shannon Array Entropy
└──────────────────────────────────┼──────────────────────────────────┘
│
▼
┌──────────────────────────────────────────────┐
│      Unified Dataclass Model Output Schema   │
└──────────────────────────────────────────────┘
```

---

## ⚡ Prerequisites & Dependency Layout

The pipeline requires **ExifTool** in your system execution path for parsing embedded vendor headers, along with core X11 runtime bindings for OpenCV.

### 1. System Binary Provisioning

```bash
# Ubuntu / Debian Linux
sudo apt-get update && sudo apt-get install -y exiftool libgl1-mesa-glx libglib2.0-0

# macOS (via Homebrew)
brew install exiftool

# Windows (via Chocolatey)
choco install exiftool

```

### 2. Package Installation

Navigate to your workspace directory containing `setup.py` or `pyproject.toml` and compile the package wheel locally:

```bash
pip install .

```

---

## 💻 Command Line Interface (CLI) Guide

Installing exposes the `image-meta` binary globally. The script handles recursive directory crawling, error isolation, and safe multi-threaded pooling.

### Basic Syntax

```bash
image-meta <target_file_or_directory_path> [options]

```

### CLI Arguments Matrix

| Argument | Flag Type | Description |
| --- | --- | --- |
| `target` | Positional | The source path to extract (Target image file or folder directory). |
| `--recursive` | Boolean | Crawls subfolders recursively when a folder is targeted. |
| `--workers N` | Integer | Max worker threads allocated to the background pool (Default: `8`). |
| `--json <file>` | String | Outputs the aggregated results schema to a structured JSON file. |
| `--csv <file>` | String | Flattens structural arrays and appends records into a tabular CSV matrix. |
| `--sqlite <file>` | String | Directly indexes, checks, and inserts structural data into a SQLite relational database. |
| `--log-level` | Choice | Configures console stream visibility (`DEBUG`, `INFO`, `WARNING`, `ERROR`). |

### Production CLI Run Configurations

```bash
# 1. Standard single-file profiling with detailed trace debug statements
image-meta sample_capture.nef --log-level=DEBUG

# 2. Batch process an entire repository using 16 concurrent threads and output to JSON
image-meta /mnt/storage/raw_dataset/ --recursive --workers 16 --json dataset_profile.json

# 3. Process an asset and populate structural, statistical, and relational indices across CSV and SQLite
image-meta /data/archive/ --csv analytical_matrix.csv --sqlite index_warehouse.db

```

---

## 🐍 Python SDK Integration Example

Import the orchestration components directly into your data preprocessing code, web backends, or ML training pipelines.

```python
from pathlib import Path
from image_metadata_tool import ImageMetadataOrchestrator
from image_metadata_tool.exporter import DataExporter

# 1. Initialize the monolithic execution orchestrator
orchestrator = ImageMetadataOrchestrator()

# 2. Extract unified metadata from an asset
target_file = Path("test_gallery/high_fashion_portrait.webp")
metadata = orchestrator.process_image(target_file)

# 3. Access strictly typed data slices directly from the returned dataclass object
print(f"File Size:          {metadata.file.file_size_bytes} bytes")
print(f"MIME Content Profile: {metadata.file.mime_type}")
print(f"MD5 Token Signature: {metadata.hashes.md5}")
print(f"Perceptual Fingerprint: {metadata.hashes.difference_hash}")
print(f"Laplacian Sharpness Value: {metadata.quality.sharpness_laplacian:.4f}")
print(f"KMeans Dominant Colors: {metadata.colors.dominant_colors_kmeans}")

# Check for warnings or non-fatal anomalies caught during extraction
if metadata.warnings:
    print(f"Execution Pipeline Warnings: {metadata.warnings}")

# 4. Serialize out to standard structured formats using the DataExporter class
DataExporter.write_json(metadata, Path("output_analytics.json"), pretty=True)
DataExporter.write_sqlite([metadata], Path("image_registry.db"))

```

---

## 🧮 Embedded Signal & Quality Analytics Matrix

The system maps properties using standard formulas to ensure accurate calculations across variable dimensions, frame limits, or color layouts:

* **Laplacian Spatial Sharpness Variance ($\sigma^2_{lap}$):** Evaluates sharpness by convolving the grayscale image matrix with a discrete Laplacian operator kernel $L$, then calculating the total variance of the resulting high-frequency distribution array:

$$\sigma^2_{lap} = \frac{1}{N}\sum_{x,y} \left( L(x,y) - \mu_{lap} \right)^2$$

* **Shannon Matrix Spatial Entropy ($H$):** Measures spatial randomness and informational noise density within the 8-bit visual spectrum space distribution:

$$H = -\sum_{i=0}^{255} P(z_i) \log_2 P(z_i)$$

* **Signal-to-Noise Ratio Approximation ($SNR_{dB}$):** Approximates the structural integrity of a signal against ambient noise patterns by calculating the ratio between the mean grayscale intensity ($\mu_{gray}$) and the standard deviation of high-frequency pixel residuals ($\sigma_{noise}$):

$$SNR_{dB} = 20 \log_{10} \left( \frac{\mu_{gray}}{\sigma_{noise} + 0.0001} \right)$$

* **Colorfulness Vector Metric:** Measures saturation levels using the Hasler and Suesstrunk algorithm over opposing color dimensions ($rg$, $yb$):

$$Metric_{color} = \sqrt{\sigma_{rg}^2 + \sigma_{yb}^2} + 0.3 \sqrt{\mu_{rg}^2 + \mu_{yb}^2}$$

---

## 🗄️ Relational Database & Indexing Architecture

When scaling metadata indexing to handle multi-terabyte image data stores, querying nested JSON files introduces substantial I/O overhead. To solve this, the tool supports standard relational normalization.

Using the database flags, the tool maps the nested Python dataclass fields directly into structured, indexed SQLite tables. This allows you to run high-speed metadata queries without loading whole image datasets into memory.

```text
                       ┌───────────────────────────┐
                       │        core_assets        │
                       ├───────────────────────────┤
                       │ sha256 (PK)               │◄──────┐
                       │ filename                  │       │
                       │ absolute_path             │       │
                       │ mime_type                 │       │
                       │ file_size_bytes           │       │
                       └─────────────┬─────────────┘       │
                                     │                     │
               ┌─────────────────────┴─────────────┐       │
               ▼                                   ▼       │
┌───────────────────────────┐       ┌───────────────────────────┐
│      asset_geometry       │       │       asset_quality       │
├───────────────────────────┤       ├───────────────────────────┤
│ sha256 (PK, FK)           │       │ sha256 (PK, FK)           │
│ width                     │       │ brightness                │
│ height                    │       │ contrast                  │
│ pixel_count               │       │ sharpness_laplacian       │
│ aspect_ratio              │       │ blur_score                │
│ megapixels                │       │ noise_estimate_sigma      │
└───────────────────────────┘       └───────────────────────────┘

```

### Production SQL Query Patterns

With the relational database populated, you can perform deep file auditing, structural queries, or dataset curation directly using standard SQL operations:

#### 1. Identifying Duplicate Files (Cryptographic Collision Inversion)

```sql
SELECT sha256, filename, absolute_path, file_size_bytes 
FROM core_assets 
WHERE sha256 IN (
    SELECT sha256 FROM core_assets GROUP BY sha256 HAVING COUNT(*) > 1
);

```

#### 2. Blurry Media Asset Isolation (Low-Pass Filter Traversal)

```sql
SELECT c.filename, c.absolute_path, q.sharpness_laplacian, q.blur_score 
FROM core_assets c
JOIN asset_quality q ON c.sha256 = q.sha256
WHERE q.sharpness_laplacian < 100.0
ORDER BY q.sharpness_laplacian ASC;

```

#### 3. ML Dataset Filtering (Multi-Criteria Feature Selection)

```sql
SELECT c.filename, g.megapixels, q.contrast, q.entropy 
FROM core_assets c
JOIN asset_geometry g ON c.sha256 = g.sha256
JOIN asset_quality q  ON c.sha256 = q.sha256
WHERE g.megapixels >= 12.0 AND q.contrast > 40.0 AND q.entropy > 5.5
ORDER BY g.megapixels DESC;

```

---

## ⚙️ Performance Tuning & Resource Safety

```text
[File Path Input] ──► Blockwise Chunking Stream (128KB) ──► [Hash Engines (MD5/SHA)]
                  ──► Direct-to-Memory Array Mapping   ──► [CV2 Matrix Decoders]

```

To parse files larger than 500 MB without triggering out-of-memory errors or system crashes, the core components operate under a zero-copy data design rule:

* **Streaming Hash Calculations**: Cryptographic modules read data in fixed 128KB binary chunks. This allows the system to generate hashes for massive image files (such as 2 GB geospatial TIFF layers) while capping Python's memory footprint at minimal levels.
* **Direct Memory Allocation**: The computer vision components bypass duplicate arrays by using NumPy's memory-mapped reading layers (`np.fromfile` combined with `cv2.imdecode`). This technique passes image binaries straight into C-allocated memory buffers, preventing duplicate data allocations in the runtime layer.
* **Downsampled Color Evaluation**: Color metrics scale efficiently by downsampling large pixel spaces. The dominant color engine automatically resizes large incoming matrices down to a standard $256 \times 256$ vector grid before executing K-Means clustering loops, ensuring stable, fast iteration times.

---

## 🛠️ Troubleshooting & Known Edge Cases

### 1. System Error: `Missing shared library libGL.so.1`

* **Root Cause**: This occurs when running on minimal Linux environments or headless containers that lack the base graphical X11 display server bindings expected by raw OpenCV implementations.
* **Resolution**: Install the required system libraries directly using apt:

```bash
sudo apt-get install -y libgl1-mesa-glx libglib2.0-0

```

Alternatively, replace `opencv-python` with the headless variant `opencv-python-headless` in your project dependencies.

### 2. Performance Bottlenecks with High Thread Counts

* **Root Cause**: While processing pixel statistics in parallel thread pools, Python's Global Interpreter Lock (GIL) can create CPU bottlenecks during heavy NumPy math operations. Additionally, spawning cold background processes for ExifTool on every loop iteration can increase system process overhead.
* **Resolution**: When processing massive batch volumes, limit the background process threads to match your hardware's true physical core count. For extreme workloads, split directory groups across separate physical nodes or look into replacing the subprocess layer with a persistent background daemon runner using ExifTool's `-stay_open` pipeline interface flags.

### 3. Unparseable Non-Standard Image Formats

* **Root Cause**: Certain proprietary or uncompressed camera RAW files (like `.CR3`, `.ARW`, or `.GPR`) may not decode correctly into standard 8-bit RGB channels when parsed using basic OpenCV decoders.
* **Resolution**: For these formats, the tool falls back gracefully. It records a warning in the `warnings` array property and skips the pixel matrix metrics while still safely extracting the complete file system properties, cryptographic hashes, and embedded ExifTool metadata fields.

---

## 🐳 Docker Deployment Deployment Guide

The package includes an optimized multi-stage build setup that automatically installs all dependencies, system libraries, and runtime workers.

### Build and Launch the Container Local Cluster

```bash
# Build production image asset locally
docker build -t image-metadata-service:latest .

# Launch service mapping the container worker port to local port 8000
docker run -d -p 8000:8000 --name metadata_cluster image-metadata-service:latest

```

### Ingesting Files via REST Endpoint

Once launched, execute high-throughput multipart streaming file uploads against the microservice cluster:

```bash
curl -X POST "http://localhost:8000/api/v1/analyze" \
     -H "accept: application/json" \
     -H "Content-Type: multipart/form-data" \
     -F "file=@capture.jpg"

```

---

## 📜 License & Compliance

This tool is distributed under the open-source **MIT License**. For complete documentation on the embedded tags, metadata keys, and system variables supported by the background extraction engine, please refer to the official [Phil Harvey ExifTool Tag Reference Documentation](https://exiftool.org/tag_names/index.html).

```text
***Follow for updates

```
