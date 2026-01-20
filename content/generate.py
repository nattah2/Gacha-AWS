#!/usr/bin/env python3

from app.config import GAME_VERSION, CONTENT_ROOT
from pathlib import Path
from typing import Dict, Any, Optional, List
import tarfile
import json
import hashlib
import os

# MASSIVE TODO
# Alright, this CDN stuff is extremely fucked. Here's the issue: The backend
# is being built before the game, which leads to some complications since I'm
# describing a schema to download things before the things that I want to download exist.
# The purpose of this file is to give a way to dynamically load content, essentially.
# Consider any live service game - each month, they push out some update with new assets, reused assets, etc.
# This scheme defines packs that.
# The fucked one is generate_manifest, because it is more or less a hack.
# Manifests should NOT be defined by folder; the purpose of them is that they separate layout from 
# and 
#
#

def generate_hash(file_path: Path) -> str:
    """Generate SHA1 hash of a file."""
    BUF_SIZE = 65536
    sha1 = hashlib.sha1()
    
    with open(file_path, 'rb') as f:
        while chunk := f.read(BUF_SIZE):
            sha1.update(chunk)
    
    return sha1.hexdigest()

def generate_manifest(
    root_dir: Path,
    manifest_id: str,
    manifest_name: str,
    manifest_description: str
) -> Path:
    """
    Generate a manifest file for all assets in root_dir.
    Returns the path to the created manifest file.
    """
    root_dir = Path(root_dir)
    
    if not root_dir.exists():
        raise FileNotFoundError(f"Root directory not found: {root_dir}")
    
    manifest = {
        "id": manifest_id,
        "name": manifest_name,
        "description": manifest_description,
        "gameVersion": GAME_VERSION,
        "assets": []
    }
    
    output_path = Path(CONTENT_ROOT) / f"{manifest_name}.json"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    for directory, _, files in os.walk(root_dir):
        for file in files:
            fullpath = Path(directory) / file
            rel_path = fullpath.relative_to(root_dir)
            
            manifest["assets"].append({
                "path": f"{{ROOT}}/{rel_path}",
                "hash": generate_hash(fullpath),
                "size": fullpath.stat().st_size
            })
    
    with open(output_path, 'w') as json_file:
        json.dump(manifest, json_file, indent=4)
    
    print(f"Manifest created: {output_path}")
    return output_path

def compress_from_manifest(
    manifest: Dict[str, Any],
    output_path: str = "archive.tar.bz2",
    compression_level: int = 9
) -> bool:
    """
    Compress files listed in manifest into a tar.bz2 archive.
    """
    assets = manifest.get("assets", [])
    
    if not assets:
        print("No files in manifest — nothing to compress.")
        return False
    
    output_p = Path(output_path)
    final_output = output_p if output_p.is_absolute() else Path(CONTENT_ROOT) / output_p
    final_output.parent.mkdir(parents=True, exist_ok=True)
    
    try:
        with tarfile.open(str(final_output), mode="w:bz2", compresslevel=compression_level) as tar:
            for entry in assets:
                file_path_str = entry.get("path")
                
                if not file_path_str:
                    print(f"Skipping entry: no path")
                    continue
                
                file_path_str = file_path_str.replace("{ROOT}", str(CONTENT_ROOT))
                file_p = Path(file_path_str)
                
                if not file_p.is_file():
                    print(f"Skipping: not found or not a file → {file_path_str}")
                    continue
                
                arcname = file_path_str.replace(str(CONTENT_ROOT) + "/", "")
                
                tar.add(
                    name=str(file_p),
                    arcname=arcname,
                    recursive=False
                )
                print(f"Added: {arcname}")
        
        print(f"Successfully created: {final_output}")
        return True
        
    except tarfile.TarError as e:
        print(f"Tar/bzip2 error: {e}")
        return False
    except OSError as e:
        print(f"File system error writing to {final_output}: {e}")
        return False
    except Exception as e:
        print(f"Unexpected error: {e}")
        return False

def read_manifest(
    file_path: Path,
    content_root: Optional[Path] = None
) -> Optional[Dict[str, Any]]:
    """
    Read and parse a manifest file, expanding {ROOT} placeholders.
    """
    if content_root is None:
        content_root = Path(CONTENT_ROOT)
    
    try:
        with open(file_path, 'r') as f:
            manifest = json.load(f)
        
        # Expand {ROOT} in all asset paths
        for entry in manifest.get("assets", []):
            if "path" in entry:
                entry["path"] = entry["path"].replace("{ROOT}", str(content_root))
        
        return manifest
        
    except FileNotFoundError:
        print(f"Manifest file not found: {file_path}")
        return None
    except json.JSONDecodeError as e:
        print(f"Invalid JSON in manifest file {file_path}: {e}")
        return None
    except Exception as e:
        print(f"Error reading manifest {file_path}: {e}")
        return None


def prepare_download_from_pack(manifest: Dict[str, Any]) -> None:
    """
    Prepare assets from manifest for download.
    """
    assets = manifest.get("assets", [])
    
    for entry in assets:
        path = entry.get("path", "Unknown")
        print(f"Preparing download: {path}")


if __name__ == '__main__':
    manifest_path = Path(CONTENT_ROOT) / "packs" / "example.json"
    manifest = read_manifest(manifest_path)
    
    if manifest:
        print(f"Loaded manifest: {manifest.get('name', 'Unknown')}")
        prepare_download_from_pack(manifest)
