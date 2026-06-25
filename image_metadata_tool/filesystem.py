"""
Low-Level Storage and Operational System Subsystem.
Extracts POSIX file flags, permissions, allocations, and MIME structures safely.
"""
import os
import mimetypes
from pathlib import Path
from image_metadata_tool.models import FileMetadata

class FilesystemAnalyzer:
    @staticmethod
    def analyze(file_path: Path) -> FileMetadata:
        """
        Executes explicit OS stat syscalls to compile complete asset location profiles.
        """
        abs_path = file_path.resolve()
        stat_result = abs_path.stat()
        
        # Determine allocated storage space vs true size
        allocated = getattr(stat_result, 'st_blocks', 0) * 512
        if allocated == 0:
            allocated = stat_result.st_size

        mime_type, _ = mimetypes.guess_type(abs_path)
        if not mime_type:
            # Basic structural fallback profiles
            ext = abs_path.suffix.lower()
            mapping = {'.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp', '.tiff': 'image/tiff'}
            mime_type = mapping.get(ext, 'application/octet-stream')

        # Owner context determination
        import os
        import sys

        # 1. Handle imports safely across platforms
        if sys.platform != "win32":
            import pwd
        else:
            try:
                import win32security
            except ImportError:
                win32security = None

        def get_file_metadata(file_path):
            stat_result = os.stat(file_path)
            
            # 2. Owner context determination
            owner = str(stat_result.st_uid) # Default fallback
            
            if sys.platform != "win32":
                # Unix/Linux path
                try:
                    owner = pwd.getpwuid(stat_result.st_uid).pw_name
                except Exception:
                    pass
            else:
                # Windows path
                if win32security:
                    try:
                        security_descriptor = win32security.GetFileSecurity(
                            file_path, win32security.OWNER_SECURITY_INFORMATION
                        )
                        owner_sid = security_descriptor.GetSecurityDescriptorOwner()
                        owner_name, domain, account_type = win32security.LookupAccountSid(None, owner_sid)
                        owner = owner_name
                    except Exception:
                        pass

            # 3. Permissions determination
            permissions = oct(stat_result.st_mode & 0o777)
            
            return owner, permissions

        owner, permissions = get_file_metadata(abs_path)

        return FileMetadata(
            filename=abs_path.name,
            extension=abs_path.suffix,
            absolute_path=str(abs_path),
            parent_directory=str(abs_path.parent),
            mime_type=mime_type,
            file_size_bytes=stat_result.st_size,
            allocated_size_bytes=allocated,
            created_time=stat_result.st_ctime,
            modified_time=stat_result.st_mtime,
            accessed_time=stat_result.st_atime,
            permissions=permissions,
            owner=owner
        )