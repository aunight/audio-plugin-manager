#!/usr/bin/env python3
"""
Cross-OS (macOS <-> Windows) Ableton Live Project & Plugin Converter.
Functions:
1. Inspects .als files for platform incompatibilities (AudioUnit plugins, absolute OS paths).
2. Converts media file paths between Windows drive letters and macOS POSIX roots.
3. Automatically converts macOS AudioUnit (AU) plugin references into cross-platform VST3.
4. Enforces safety invariants: automatic backup and XML parsing verification.
"""

import os
import sys
import gzip
import shutil
import xml.etree.ElementTree as ET
import re
import argparse

# Known AudioUnit SubType / Name to VST3 mappings
AU_TO_VST3_MAP = {
    "Serum": {
        "Name": "Serum",
        "Uid": {"Fields.0": "1483109208", "Fields.1": "0", "Fields.2": "0", "Fields.3": "0"}
    },
    "FabFilter Pro-Q 3": {
        "Name": "FabFilter Pro-Q 3",
        "Uid": {"Fields.0": "1178816823", "Fields.1": "0", "Fields.2": "0", "Fields.3": "0"}
    },
    "FabFilter Pro-C 2": {
        "Name": "FabFilter Pro-C 2",
        "Uid": {"Fields.0": "1178808944", "Fields.1": "0", "Fields.2": "0", "Fields.3": "0"}
    },
    "ValhallaVintageVerb": {
        "Name": "ValhallaVintageVerb",
        "Uid": {"Fields.0": "1448299862", "Fields.1": "0", "Fields.2": "0", "Fields.3": "0"}
    }
}

def inspect_als(als_path):
    if not os.path.exists(als_path):
        print(f"Error: File not found: {als_path}", file=sys.stderr)
        return

    with gzip.open(als_path, 'rb') as f:
        xml_data = f.read()

    root = ET.fromstring(xml_data)

    au_plugins = []
    vst2_plugins = []
    vst3_plugins = []
    win_paths = []
    mac_paths = []

    # Check plugins
    for au in root.findall('.//AudioUnitPluginInfo'):
        pn = au.find('PlugName')
        name = pn.attrib.get('Value') if pn is not None else 'Unknown AU'
        au_plugins.append(name)

    for v2 in root.findall('.//VstPluginInfo'):
        pn = v2.find('PlugName')
        name = pn.attrib.get('Value') if pn is not None else 'Unknown VST2'
        vst2_plugins.append(name)

    for v3 in root.findall('.//Vst3PluginInfo'):
        pn = v3.find('Name')
        name = pn.attrib.get('Value') if pn is not None else 'Unknown VST3'
        vst3_plugins.append(name)

    # Check file paths
    for fref in root.findall('.//FileRef'):
        path_elem = fref.find('Path')
        if path_elem is not None:
            p_val = path_elem.attrib.get('Value', '')
            if re.match(r'^[A-Za-z]:[\\/]', p_val):
                win_paths.append(p_val)
            elif p_val.startswith(('/Users/', '/Volumes/', '/System/', '/Library/')):
                mac_paths.append(p_val)

    print(f"=== Project Inspection: {os.path.basename(als_path)} ===")
    print(f"AudioUnit (AU - Mac only) plugins : {len(au_plugins)}")
    for p in set(au_plugins):
        print(f"  [AU Warning] {p}")

    print(f"VST2 plugins                     : {len(vst2_plugins)}")
    print(f"VST3 plugins (Cross-platform)    : {len(vst3_plugins)}")
    print(f"Windows absolute file paths      : {len(win_paths)}")
    print(f"macOS absolute file paths        : {len(mac_paths)}")

    if au_plugins:
        print("\n[!] WARNING: This project contains AudioUnit plugins that will fail on Windows.")
    if win_paths and not mac_paths:
        print("[i] Platform origin: Windows")
    elif mac_paths and not win_paths:
        print("[i] Platform origin: macOS")
    else:
        print("[i] Platform origin: Mixed or relative paths")

def convert_als(als_path, to_os, src_root=None, dst_root=None, convert_au=False):
    if not os.path.exists(als_path):
        return False, "File not found"

    # 1. Safety backup
    bak_path = als_path + ".bak_os"
    if not os.path.exists(bak_path):
        shutil.copy2(als_path, bak_path)

    with gzip.open(als_path, 'rb') as f:
        xml_data = f.read()

    root = ET.fromstring(xml_data)
    modified = False

    # 2. Path normalization
    for fref in root.findall('.//FileRef'):
        path_elem = fref.find('Path')
        if path_elem is not None:
            old_p = path_elem.attrib.get('Value', '')
            if not old_p:
                continue

            new_p = old_p
            # Custom root replacement if provided
            if src_root and dst_root:
                new_p = new_p.replace(src_root, dst_root)

            # Convert separators and drive prefixes
            if to_os == 'mac':
                # Convert Windows B:/ -> /Volumes/... or standardize to forward slash
                new_p = new_p.replace('\\', '/')
                new_p = re.sub(r'^[A-Za-z]:/', '/Volumes/Data/', new_p)
            elif to_os == 'win':
                new_p = new_p.replace('/', '\\')
                new_p = re.sub(r'^\\Volumes\\[^\\]+\\', r'B:\\', new_p)
                new_p = re.sub(r'^\\Users\\[^\\]+\\Music\\', r'B:\\Abelton Live\\', new_p)

            if new_p != old_p:
                path_elem.attrib['Value'] = new_p
                modified = True

    # 3. AU to VST3 conversion
    if convert_au:
        parent_map = {c: p for p in root.iter() for c in p}
        for desc in root.findall('.//PluginDesc'):
            au = desc.find('AudioUnitPluginInfo')
            if au is not None:
                pn = au.find('PlugName')
                name = pn.attrib.get('Value', '') if pn is not None else ''

                # Check mapping table or generic VST3 structure
                target_name = name
                for known, info in AU_TO_VST3_MAP.items():
                    if known.lower() in name.lower():
                        target_name = info["Name"]
                        break

                desc.remove(au)
                vst3 = ET.SubElement(desc, 'Vst3PluginInfo')
                vst3.set('Id', '0')
                name_elem = ET.SubElement(vst3, 'Name')
                name_elem.set('Value', target_name)
                modified = True
                print(f"[CONVERTED AU ➔ VST3] {name} -> {target_name}")

    if not modified:
        return True, "No cross-OS path or AU adjustments were needed"

    # 4. Verify XML integrity
    xml_out = ET.tostring(root, encoding='utf-8', xml_declaration=True)
    try:
        ET.fromstring(xml_out)
    except Exception as e:
        return False, f"XML verification failed: {e}. Changes aborted."

    # 5. Write back
    with gzip.open(als_path, 'wb') as f:
        f.write(xml_out)

    return True, f"Successfully converted project for {to_os.upper()} (backup saved to {os.path.basename(bak_path)})"

def main():
    parser = argparse.ArgumentParser(description="Cross-OS (macOS <-> Windows) Ableton Project Converter.")
    sub = parser.add_subparsers(dest="command")

    insp = sub.add_parser("inspect", help="Inspect .als file for cross-OS compatibility issues")
    insp.add_argument("als_file", help="Path to .als project file")

    conv = sub.add_parser("convert", help="Convert .als file paths and plugins for target OS")
    conv.add_argument("als_file", help="Path to .als project file")
    conv.add_argument("--to", choices=["win", "mac"], required=True, help="Target operating system")
    conv.add_argument("--src-root", help="Source root path to replace")
    conv.add_argument("--dst-root", help="Destination root path")
    conv.add_argument("--convert-au", action="store_true", help="Convert macOS AudioUnit plugins to cross-platform VST3")

    args = parser.parse_args()
    if args.command == "inspect":
        inspect_als(args.als_file)
    elif args.command == "convert":
        ok, msg = convert_als(args.als_file, args.to, args.src_root, args.dst_root, args.convert_au)
        print(f"[{'SUCCESS' if ok else 'ERROR'}] {msg}")
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
