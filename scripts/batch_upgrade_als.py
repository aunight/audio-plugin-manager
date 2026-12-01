#!/usr/bin/env python3
"""
Batch Upgrade Plugins in Ableton Live (.als) Project Files.
Supports:
1. VST2 to VST2 upgrades (ShaperBox 2->3, Kickstart 1->2, Pro-C 2->3, Saturn 1->2)
2. VST3 to VST3 name updates (RX 11 -> RX 12)
3. Safety invariants: Central backup, local .als.bak, and XML parsing verification.
"""

import os
import sys
import gzip
import shutil
import xml.etree.ElementTree as ET
import re
import argparse

def upgrade_als_file(als_path, backup_dir=None):
    if not os.path.exists(als_path):
        return False, "File not found"

    # 1. Create backups
    bak_local = als_path + ".bak_upg"
    if not os.path.exists(bak_local):
        shutil.copy2(als_path, bak_local)

    if backup_dir:
        os.makedirs(backup_dir, exist_ok=True)
        rel = os.path.basename(als_path)
        shutil.copy2(als_path, os.path.join(backup_dir, rel))

    # 2. Read and decompress
    with gzip.open(als_path, 'rb') as f:
        xml_bytes = f.read()

    orig_bytes = xml_bytes
    modified = False

    # Upgrade Rules: (Pattern, Replacement)
    rules = [
        # ShaperBox 2 -> 3
        (rb'<PlugName Value="ShaperBox 2" />\s*<UniqueId Value="1128746034" />',
         rb'<PlugName Value="ShaperBox 3" />\n\t\t\t\t\t\t\t\t<UniqueId Value="1128746035" />'),
        (rb'ShaperBox 2\.dll', rb'ShaperBox 3.dll'),

        # Kickstart 1 -> 2
        (rb'<PlugName Value="Kickstart-64bit" />\s*<UniqueId Value="1129204563" />',
         rb'<PlugName Value="Kickstart 2" />\n\t\t\t\t\t\t\t\t<UniqueId Value="1129204530" />'),
        (rb'Kickstart-64bit\.dll', rb'Kickstart 2.dll'),

        # Pro-C 2 -> 3
        (rb'<PlugName Value="FabFilter Pro-C 2" />\s*<UniqueId Value="1178808944" />',
         rb'<PlugName Value="FabFilter Pro-C 3" />\n\t\t\t\t\t\t\t\t<UniqueId Value="1178809200" />'),
        (rb'FabFilter Pro-C 2\.dll', rb'FabFilter Pro-C 3.dll'),

        # Saturn 1 -> 2
        (rb'<PlugName Value="FabFilter Saturn" />\s*<UniqueId Value="1179869556" />',
         rb'<PlugName Value="FabFilter Saturn 2" />\n\t\t\t\t\t\t\t\t<UniqueId Value="1179857505" />'),
        (rb'FabFilter Saturn\.dll', rb'FabFilter Saturn 2.dll'),

        # iZotope RX 11 -> 12
        (rb'<Name Value="RX 11 ([^"]+)" />', rb'<Name Value="RX 12 \1" />'),
    ]

    for pat, rep in rules:
        new_bytes, count = re.subn(pat, rep, xml_bytes)
        if count > 0:
            xml_bytes = new_bytes
            modified = True

    if not modified:
        return False, "No target plugins found to upgrade"

    # 3. VERIFY XML INTEGRITY BEFORE SAVING
    try:
        ET.fromstring(xml_bytes)
    except Exception as e:
        return False, f"XML verification failed: {e}. Changes aborted."

    # 4. Write back gzip
    with gzip.open(als_path, 'wb') as f:
        f.write(xml_bytes)

    return True, "Successfully upgraded and verified XML"

def main():
    parser = argparse.ArgumentParser(description="Batch upgrade plugins inside Ableton Live projects.")
    parser.add_argument("path", help="Path to single .als file or directory of projects")
    parser.add_argument("--backup-dir", default=None, help="Directory to store central backups")
    args = parser.parse_args()

    target = args.path
    if os.path.isfile(target) and target.endswith('.als'):
        success, msg = upgrade_als_file(target, args.backup_dir)
        print(f"[{'OK' if success else 'SKIP'}] {target}: {msg}")
    elif os.path.isdir(target):
        count = 0
        for root, dirs, files in os.walk(target):
            if '_Backup' in root or 'Backup' in root:
                continue
            for f in files:
                if f.endswith('.als'):
                    p = os.path.join(root, f)
                    ok, msg = upgrade_als_file(p, args.backup_dir)
                    if ok:
                        print(f"[UPGRADED] {f}")
                        count += 1
        print(f"Finished batch upgrade. Modified {count} project(s).")

if __name__ == '__main__':
    main()
