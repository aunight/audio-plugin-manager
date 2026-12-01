#!/usr/bin/env python3
"""
Extract FXP Presets from Ableton Live (.als) Project Files.
Parses VST2 <Buffer> nodes, decompresses zlib streams, extracts preset names,
and wraps them into standard 60-byte VST2 FPCh FXP files compatible with Serum,
FabFilter, Sylenth1, and all VST2/VST3 synths.
"""

import os
import sys
import gzip
import xml.etree.ElementTree as ET
import binascii
import re
import zlib
import struct
import argparse

def extract_presets_from_als(als_path, output_dir, target_plugin='serum'):
    if not os.path.exists(als_path):
        print(f"File not found: {als_path}", file=sys.stderr)
        return []

    with gzip.open(als_path, 'rb') as f:
        xml_data = f.read()

    root = ET.fromstring(xml_data)
    os.makedirs(output_dir, exist_ok=True)
    extracted = []

    for t in root.findall('.//MidiTrack'):
        ne = t.find('.//Name/EffectiveName')
        tname = ne.attrib.get('Value', 'Track') if ne is not None else 'Track'

        for v in t.findall('.//VstPluginInfo'):
            pn = v.find('PlugName')
            plug_name = pn.attrib.get('Value', '') if pn is not None else ''
            if target_plugin.lower() in plug_name.lower():
                buf = v.find('.//Buffer')
                if buf is not None and buf.text:
                    cleaned = re.sub(r'[^0-9a-fA-F]', '', buf.text)
                    raw = binascii.unhexlify(cleaned)

                    try:
                        decomp = zlib.decompress(raw)
                    except Exception as e:
                        print(f"Warning: could not decompress buffer for track {tname}: {e}")
                        decomp = raw

                    # Search for preset name inside the decompressed chunk
                    strings = re.findall(rb'[A-Za-z0-9 _\-]{4,}', decomp)
                    pname = 'Preset'
                    for s in strings:
                        s_str = s.decode(errors='ignore').strip()
                        if any(prefix in s_str for prefix in ['PD -', 'LD -', 'PL -', 'BA -', 'FX -', 'BS -', 'KEY -']):
                            pname = s_str
                            break
                    if pname == 'Preset' and len(strings) > 2:
                        pname = strings[2].decode(errors='ignore').strip()

                    # Standard VST2 FXP 60-byte header:
                    # 'CcnK', byteSize, 'FPCh', version(1), 'XfsX', fxVersion(1), numParams(1), prgName(28s), chunkSize
                    prg_name_bytes = pname.encode('utf-8')[:27].ljust(28, b'\x00')
                    byte_size = len(raw) + 52
                    chunk_size = len(raw)

                    fxp_header = struct.pack('>4si4si4sii28si',
                        b'CcnK',
                        byte_size,
                        b'FPCh',
                        1,
                        b'XfsX',
                        1,
                        1,
                        prg_name_bytes,
                        chunk_size
                    )
                    fxp_data = fxp_header + raw

                    filename = f"{tname} - {pname}.fxp".replace('/', '_').replace('\\', '_')
                    out_path = os.path.join(output_dir, filename)
                    with open(out_path, 'wb') as out_f:
                        out_f.write(fxp_data)

                    extracted.append((tname, pname, out_path, len(fxp_data)))

    return extracted

def main():
    parser = argparse.ArgumentParser(description="Extract FXP presets from Ableton Live project files.")
    parser.add_argument("als_file", help="Path to .als project file")
    parser.add_argument("output_dir", help="Directory where .fxp presets will be saved")
    parser.add_argument("--plugin", default="serum", help="Target plugin name filter (default: serum)")
    args = parser.parse_args()

    results = extract_presets_from_als(args.als_file, args.output_dir, args.plugin)
    print(f"Successfully extracted {len(results)} preset(s):")
    for tname, pname, out_p, sz in results:
        print(f"  [{tname}] {pname} -> {out_p} ({sz} bytes)")

if __name__ == '__main__':
    main()
