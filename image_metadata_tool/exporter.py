"""
Data Architecture Serialization Engine.
Maps runtime Dataclass objects to structured formats like JSON, CSV, and SQLite.
"""
import json
import csv
import sqlite3
import dataclasses
from pathlib import Path
from typing import Any, Dict, List

class DataExporter:
    @staticmethod
    def to_dict(metadata: Any) -> Dict[str, Any]:
        """
        Converts nested dataclass layers into standard python primitive types.
        """
        return dataclasses.asdict(metadata)

    @staticmethod
    def write_json(metadata: Any, output_path: Path, pretty: bool = True) -> None:
        """
        Serializes data to disk as a validated JSON object.
        """
        data = DataExporter.to_dict(metadata)
        indent = 4 if pretty else None
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=indent, ensure_ascii=False)

    @staticmethod
    def write_csv(metadata_list: List[Any], output_path: Path) -> None:
        """
        Flattens complex image metadata models into a tabular format for CSV export.
        """
        if not metadata_list:
            return

        flattened_records = []
        for meta in metadata_list:
            flat_dict = {}
            raw_dict = DataExporter.to_dict(meta)
            
            # Internal flattening mapping function closure
            def flatten(current_node: Any, prefix: str = ''):
                if isinstance(current_node, dict):
                    for k, v in current_node.items():
                        flatten(v, f"{prefix}{k}_")
                elif isinstance(current_node, (list, tuple)):
                    flat_dict[prefix[:-1]] = str(current_node)
                else:
                    flat_dict[prefix[:-1]] = current_node

            for category, contents in raw_dict.items():
                if category in ['warnings', 'errors', 'processing_time_ms']:
                    flat_dict[category] = str(contents)
                else:
                    flatten(contents, f"{category}_")
            flattened_records.append(flat_dict)

        headers = flattened_records[0].keys()
        with open(output_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            writer.writerows(flattened_records)

    @staticmethod
    def write_sqlite(metadata_list: List[Any], database_path: Path) -> None:
        """
        Maps nested python dictionary trees directly to transactional SQLite schemas.
        """
        if not metadata_list:
            return

        conn = sqlite3.connect(database_path)
        cursor = conn.cursor()

        # Dynamic creation of indexed structural schema definitions
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS asset_registry (
                file_signature TEXT PRIMARY KEY,
                filename TEXT,
                file_path TEXT,
                megapixels REAL,
                file_size_bytes INTEGER,
                md5_checksum TEXT,
                raw_payload_json TEXT
            )
        """)

        for meta in metadata_list:
            m_dict = DataExporter.to_dict(meta)
            cursor.execute(
                "INSERT OR REPLACE INTO asset_registry VALUES (?, ?, ?, ?, ?, ?, ?)",
                (
                    m_dict['hashes']['sha256'],
                    m_dict['file']['filename'],
                    m_dict['file']['absolute_path'],
                    m_dict['image']['megapixels'],
                    m_dict['file']['file_size_bytes'],
                    m_dict['hashes']['md5'],
                    json.dumps(m_dict, ensure_ascii=False)
                )
            )
        conn.commit()
        conn.close()