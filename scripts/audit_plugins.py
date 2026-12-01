#!/usr/bin/env python3
"""
Plugin Audit Script:
Scans installed VST2 / VST3 / CLAP plugins across target directories,
cross-references with Ableton Live (.als) project files, and reports:
1. Active plugins in use and their project count
2. Unused plugins (candidates for deletion or offloading)
3. Duplicates across drives (e.g., C: vs B:)
"""

import os
import sys
import gzip
import re
from collections import defaultdict

def scan_installed_plugins(plugin_dirs):
    installed = {}
    for d in plugin_dirs:
        if not os.path.exists(d):
            continue
        for root, dirs, files in os.walk(d):
            for f in files:
                ext = os.path.splitext(f)[1].lower()
                if ext in ('.dll', '.vst3', '.clap'):
                    full_p = os.path.join(root, f)
                    base_name = f
                    if base_name not in installed:
                        installed[base_name] = []
                    installed[base_name].append(full_p)
    return installed

def scan_project_usage(projects_dir):
    usage = defaultdict(set)
    if not os.path.exists(projects_dir):
        print(f"Projects directory not found: {projects_dir}", file=sys.stderr)
        return usage

    for root, dirs, files in os.walk(projects_dir):
        if '_Backup' in root or 'Backup' in root:
            continue
        for f in files:
            if f.endswith('.als'):
                als_p = os.path.join(root, f)
                try:
                    with gzip.open(als_p, 'rb') as gz:
                        content = gz.read()
                        # Extract VST2 names
                        vst2 = re.findall(rb'<PlugName\s+Value="([^"]+)"', content)
                        for v in vst2:
                            name = v.decode(errors='ignore')
                            usage[name].add(f)
                            usage[name + '.dll'].add(f)
                        # Extract VST3 names
                        vst3 = re.findall(rb'<Name\s+Value="([^"]+)"', content)
                        for v in vst3:
                            name = v.decode(errors='ignore')
                            usage[name].add(f)
                            usage[name + '.vst3'].add(f)
                except Exception:
                    pass
    return usage

def main():
    plugin_dirs = [
        r'B:\VST3',
        r'B:\VST2',
        r'C:\Program Files\Common Files\VST3'
    ]
    projects_dir = r'B:\Abelton Live'

    print("--- Scanning installed plugins ---")
    installed = scan_installed_plugins(plugin_dirs)
    print(f"Total unique plugin names found: {len(installed)}")

    print("--- Scanning project usage ---")
    usage = scan_project_usage(projects_dir)

    print("\n=== Duplicates Across Paths ===")
    for name, paths in installed.items():
        if len(paths) > 1:
            print(f"[DUPLICATE] {name}:")
            for p in paths:
                print(f"  - {p}")

    print("\n=== Unused Plugins (0 projects found) ===")
    unused = []
    for name, paths in installed.items():
        clean_name = os.path.splitext(name)[0]
        if name not in usage and clean_name not in usage:
            unused.append((name, paths[0]))

    print(f"Total unused plugin files: {len(unused)}")
    for name, p in sorted(unused[:30]):
        print(f"  [UNUSED] {name} -> {p}")
    if len(unused) > 30:
        print(f"  ... and {len(unused) - 30} more.")

if __name__ == '__main__':
    main()
