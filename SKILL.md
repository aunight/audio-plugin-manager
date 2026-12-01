---
name: audio-plugin-manager
description: >-
  Audit, upgrade, migrate, offload, and wrap VST2/VST3/CLAP plugins across DAW projects (especially Ableton Live), extract presets from project chunks, clean plugin directories, and convert projects across operating systems (macOS <-> Windows).
---

# Audio Plugin Manager

Comprehensive lifecycle management for VST2, VST3, CLAP, and Max for Live (M4L) devices across DAW production environments, specializing in Ableton Live (`.als`) project batch migrations, preset recovery, and clean disk maintenance.

## Core Safety Invariants

1. **Zero Data Loss on Project Modifications**:
   - Never modify an `.als` project file without creating a local `.als.bak_upg` backup and a timestamped central backup in `_Backup_Batch_Upgrade_<date>/`.
   - Before writing back to `.als`, always verify the modified XML with `xml.etree.ElementTree.fromstring()` to ensure 100% parsing integrity.
2. **Drive & Path Discipline**:
   - Never store unnecessary symlinks, caches, or binaries on drive `C:`. Keep all primary VST libraries, wrapper caches, and symlinks on dedicated storage drives (e.g., `B:`).
   - When deleting legacy/duplicate plugins, confirm whether other active projects still reference them.
3. **Sound Fidelity Preservation on VST2 ➔ VST3 Migrations**:
   - VST2 stores plugin state as hex-encoded Zlib `<Buffer>` chunks; VST3 stores `<ProcessorState>` in vendor-specific formats.
   - When migrating across architectures (e.g., Serum 1 VST2 ➔ Serum 2 VST3), **always extract the raw patch data into standard `.fxp` preset files first** and place them in the project's `Presets/` folder and the vendor's User Presets folder.
4. **Metadata-Driven Offloading**:
   - When offloading/retiring plugins to cold storage, always write an adjacent `.plugoff-meta.json` containing the original absolute path, architecture, file size, and timestamp for 1-click restoration.

---

## Operating Modes

### Mode 1: Plugin Audit & Duplicate Cleanup
Scan installed plugins and cross-reference them against all DAW project files to identify unused plugins and cross-drive duplicates.

```bash
python D:/Skills/audio-plugin-manager/scripts/audit_plugins.py
```
- **Duplicate Rule**: If a VST3 exists on both `C:\Program Files\Common Files\VST3` and `B:\VST3`, preserve drive `B:` and delete the duplicate on `C:` to free space.
- **Unused Rule**: Cross-reference against the project scan. Never delete a plugin without user confirmation.

---

### Mode 2: In-Family Batch Project Upgrade
Upgrade projects referencing older plugin versions (e.g. ShaperBox 2 ➔ 3, Kickstart 1 ➔ 2, Pro-C 2 ➔ 3, Saturn 1 ➔ 2, RX 11 ➔ 12) without breaking audio rendering.

```bash
# Single project:
python D:/Skills/audio-plugin-manager/scripts/batch_upgrade_als.py "B:/Abelton Live/Project/Project.als" --backup-dir "B:/Abelton Live/_Backup_Batch_Upgrade_20261110"

# Entire directory of projects:
python D:/Skills/audio-plugin-manager/scripts/batch_upgrade_als.py "B:/Abelton Live" --backup-dir "B:/Abelton Live/_Backup_Batch_Upgrade_20261110"
```
For plugin IDs and XML tags, see [references/plugin_migration_matrix.md](references/plugin_migration_matrix.md).

---

### Mode 3: Cross-Architecture Migration & Preset Extraction
When upgrading plugins across incompatible binary formats (e.g. Serum VST2 ➔ Serum 2 VST3):

1. **Extract FXP Presets from Project Chunks**:
   ```bash
   python D:/Skills/audio-plugin-manager/scripts/extract_fxp_chunk.py "B:/Abelton Live/My Song/My Song.als" "F:/VSTPlugIns/Serum 2 Presets/Presets/User/My Song" --plugin serum
   ```
   - Automatically parses `<Buffer>`, decompresses Zlib data, detects preset names, and wraps the chunk with the standard 60-byte VST2 FPCh header (`CcnK`).
2. **Inject VST3 Device Nodes into `.als`**:
   - Replace `<VstPluginInfo>` inside `<PluginDesc>` with the verified `<Vst3PluginInfo>` template.
   - Save the converted project as `<ProjectName> (Converted).als`.
   - See [references/als_xml_structure.md](references/als_xml_structure.md) for detailed node structures.

---

### Mode 4: Offloading & Cold Archival (`plugoff`)
Archive retired legacy plugins to an external or secondary drive (e.g. `A:\VST\`) to keep DAW plugin scanners fast and clean.

```bash
# Offload a retired plugin:
python D:/Skills/audio-plugin-manager/scripts/offload_plugin.py offload "B:/VST2/Kickstart-64bit.dll" "A:/VST"

# Restore when an old project needs it:
python D:/Skills/audio-plugin-manager/scripts/offload_plugin.py restore "A:/VST/Kickstart-64bit.dll.plugoff-meta.json"
```

---

### Mode 5: Max for Live (M4L) Device Wrapping
Wrap third-party VST2/VST3 plugins into `.amxd` devices to expose core parameters directly in Ableton Live's bottom device rack without opening floating GUI windows.

- **`vst~` Object Configuration**:
  - Always hardcode the exact path or use dynamic search: `vst~ "B:/VST3/Plugin.vst3"`.
  - Set `parameter_enable: 1` on all UI knobs (`live.dial`, `live.slider`, `live.tab`) to enable Live parameter automation.
  - Set parameter properties: `_parameter_shortname`, `_parameter_longname`, `_parameter_range`, and `_parameter_unitstyle`.
- **Target Location**:
  - Deploy `.amxd` to `B:\AL\Ableton\User Library\Presets\Audio Effects\Max Audio Effect\` and `B:\AL\Ableton\User Library\Device\`.

---

### Mode 6: Cross-OS Project Migration (macOS ↔ Windows)
Resolve cross-platform path incompatibilities and convert platform-locked macOS AudioUnit (AU) plugins to universal VST3 format.

1. **Inspect Project for Platform Issues**:
   ```bash
   python D:/Skills/audio-plugin-manager/scripts/cross_os_converter.py inspect "B:/Abelton Live/Project/Project.als"
   ```
   - Detects presence of Mac-exclusive `<AudioUnitPluginInfo>` instances.
   - Detects platform-specific absolute sample paths (`B:/...` vs `/Volumes/...` vs `/Users/...`).

2. **Convert Paths & AU Plugins for Target OS**:
   ```bash
   # Convert a macOS project for Windows (converts AU to VST3 and fixes paths to B:/):
   python D:/Skills/audio-plugin-manager/scripts/cross_os_converter.py convert "B:/Abelton Live/MacProject/Song.als" --to win --convert-au

   # Convert a Windows project for macOS:
   python D:/Skills/audio-plugin-manager/scripts/cross_os_converter.py convert "B:/Abelton Live/WinProject/Song.als" --to mac --src-root "B:/" --dst-root "/Volumes/ProductionDrive/"
   ```
   - Automatically saves `.als.bak_os` backup before writing.
   - Validates XML tree parsing before file save.
   - See [references/cross_os_migration.md](references/cross_os_migration.md) for full AU/VST3 mapping rules.
