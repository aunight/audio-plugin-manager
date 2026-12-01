#!/usr/bin/env python3
r"""
Offload and Archive Retired Audio Plugins.
Moves plugins to cold storage (e.g. A:\VST\) and creates a matching
`.plugoff-meta.json` file recording original location, architecture,
timestamp, and manufacturer. Supports 1-click restore.
"""

import os
import sys
import shutil
import json
import datetime
import argparse

def offload_plugin(plugin_path, archive_dir):
    if not os.path.exists(plugin_path):
        return False, f"Source plugin not found: {plugin_path}"

    os.makedirs(archive_dir, exist_ok=True)
    filename = os.path.basename(plugin_path)
    dest_path = os.path.join(archive_dir, filename)

    # Determine format
    ext = os.path.splitext(filename)[1].lower()
    fmt = "vst3" if ext == ".vst3" else ("vst" if ext == ".dll" else ext.strip('.'))

    # Build metadata
    meta = {
        "originalPath": os.path.abspath(plugin_path),
        "offloadedAt": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "format": fmt,
        "size": os.path.getsize(plugin_path) if os.path.isfile(plugin_path) else 0,
        "filename": filename
    }

    # Move file or directory
    if os.path.exists(dest_path):
        if os.path.isdir(dest_path):
            shutil.rmtree(dest_path)
        else:
            os.remove(dest_path)

    shutil.move(plugin_path, dest_path)

    # Write metadata JSON
    meta_path = dest_path + ".plugoff-meta.json"
    with open(meta_path, 'w', encoding='utf-8') as f:
        json.dump(meta, f, indent=2, ensure_ascii=False)

    return True, f"Offloaded to {dest_path} with metadata"

def restore_plugin(meta_file_path):
    if not os.path.exists(meta_file_path):
        return False, f"Meta file not found: {meta_file_path}"

    with open(meta_file_path, 'r', encoding='utf-8') as f:
        meta = json.load(f)

    orig_path = meta.get("originalPath")
    if not orig_path:
        return False, "originalPath missing from meta file"

    archived_file = meta_file_path.replace(".plugoff-meta.json", "")
    if not os.path.exists(archived_file):
        return False, f"Archived plugin missing: {archived_file}"

    os.makedirs(os.path.dirname(orig_path), exist_ok=True)
    shutil.move(archived_file, orig_path)
    os.remove(meta_file_path)

    return True, f"Restored {archived_file} back to {orig_path}"

def main():
    parser = argparse.ArgumentParser(description="Offload or restore audio plugins.")
    subparsers = parser.add_subparsers(dest="command")

    off_p = subparsers.add_parser("offload")
    off_p.add_argument("plugin_path", help="Path to plugin to archive")
    off_p.add_argument("archive_dir", help="Destination archive directory")

    res_p = subparsers.add_parser("restore")
    res_p.add_argument("meta_file", help="Path to .plugoff-meta.json file")

    args = parser.parse_args()
    if args.command == "offload":
        ok, msg = offload_plugin(args.plugin_path, args.archive_dir)
        print(f"[{'SUCCESS' if ok else 'ERROR'}] {msg}")
    elif args.command == "restore":
        ok, msg = restore_plugin(args.meta_file)
        print(f"[{'SUCCESS' if ok else 'ERROR'}] {msg}")
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
