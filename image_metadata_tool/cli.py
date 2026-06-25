"""
Multithreaded Orchestration Engine and Unified CLI Console.
Handles concurrent batch processing, progress updates, and structured exports.
"""
import argparse
import sys
import logging
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from image_metadata_tool import ImageMetadataOrchestrator
from image_metadata_tool.exporter import DataExporter
from image_metadata_tool.config import configure_logger, DEFAULT_MAX_WORKERS

logger = logging.getLogger("image_metadata_tool")

def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Production-Grade Image Metadata Extraction and Analysis Pipeline Engine."
    )
    parser.add_argument("target", type=str, help="Target processing path (File or Directory folder location)")
    parser.add_argument("--recursive", action="store_true", help="Enables deep nested directory lookups")
    parser.add_argument("--workers", type=int, default=DEFAULT_MAX_WORKERS, help="Parallel execution pool threads allocation size")
    parser.add_argument("--json", type=str, metavar="OUTPUT_PATH", help="Export matching entities to verified structured target JSON file")
    parser.add_argument("--csv", type=str, metavar="OUTPUT_PATH", help="Export metrics arrays to flattened CSV table layout matrix")
    parser.add_argument("--sqlite", type=str, metavar="OUTPUT_PATH", help="Store payloads directly to target transactional SQLite datastore tables")
    parser.add_argument("--log-level", type=str, default="INFO", choices=["DEBUG", "INFO", "WARNING", "ERROR"], help="Console visibility levels configuration logging metrics")
    return parser.parse_args()

def collect_assets(target_path: Path, recursive: bool) -> list[Path]:
    """
    Scans the target path and returns a list of supported image files.
    """
    valid_extensions = {'.jpg', '.jpeg', '.png', '.webp', '.tiff', '.tif', '.bmp', '.heic', '.dng'}
    if target_path.is_file():
        return [target_path] if target_path.suffix.lower() in valid_extensions else []
    
    pattern = "**/*" if recursive else "*"
    return [p for p in target_path.glob(pattern) if p.is_file() and p.suffix.lower() in valid_extensions]

def main() -> None:
    args = parse_arguments()
    numeric_level = getattr(logging, args.log_level.upper(), logging.INFO)
    configure_logger(log_level=numeric_level)

    target_path = Path(args.target)
    if not target_path.exists():
        logger.error(f"Provided source runtime execution path is invalid or missing entirely: {target_path}")
        sys.exit(1)

    assets = collect_assets(target_path, args.recursive)
    if not assets:
        logger.warning("No operational structural image configurations parsed out from targets.")
        sys.exit(0)

    logger.info(f"Initialized processing queue for {len(assets)} image assets using {args.workers} workers...")

    orchestrator = ImageMetadataOrchestrator()
    results = []

    # Safe Multi-Threaded Ingestion Environment
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        future_to_path = {executor.submit(orchestrator.process_image, path): path for path in assets}
        
        completed_count = 0
        for future in as_completed(future_to_path):
            path = future_to_path[future]
            completed_count += 1
            try:
                meta_payload = future.result()
                results.append(meta_payload)
                logger.info(f"[{completed_count}/{len(assets)}] Extracted successfully: '{path.name}' within {meta_payload.processing_time_ms}ms")
            except Exception as exc:
                logger.error(f"Execution crashed unexpectedly on file asset path instance: '{path}' -> Exception context: {str(exc)}")

    # Execution of Export Configurations
    if args.json:
        out = Path(args.json)
        # Direct file target optimization for single assets
        if len(results) == 1:
            DataExporter.write_json(results[0], out)
        else:
            dicts = [DataExporter.to_dict(r) for r in results]
            with open(out, 'w', encoding='utf-8') as f:
                json.dump(dicts, f, indent=4, ensure_ascii=False)
        logger.info(f"JSON export completed successfully to target file path: '{out}'")

    if args.csv:
        out = Path(args.csv)
        DataExporter.write_csv(results, out)
        logger.info(f"CSV structural transformations written successfully to target file path: '{out}'")

    if args.sqlite:
        out = Path(args.sqlite)
        DataExporter.write_sqlite(results, out)
        logger.info(f"SQLite indexing successfully committed to target datastore instance: '{out}'")

if __name__ == "__main__":
    main()