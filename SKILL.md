---
name: audio-plugin-manager
description: >-
  Audit, upgrade, migrate, offload, and wrap VST2/VST3/CLAP plugins across DAW projects (especially Ableton Live), extract presets from project chunks, clean plugin directories, and convert projects across operating systems (macOS and Windows).
---

# Audio Plugin Manager

Comprehensive lifecycle management for VST2, VST3, CLAP, and Max for Live (M4L) devices across DAW production environments, specializing in Ableton Live (`.als`) project batch migrations, preset recovery, and clean disk maintenance.

## Core Safety Invariants

1. **Backups and project integrity**:
   - Before modifying a project, create a restorable backup of its current state. Preserve directory structure and distinguish same-named files in batch backups.
   - Before writing back to `.als`, verify that the modified XML parses. Then check the result in the DAW.
2. **Drive & Path Discipline**:
   - Check every affected DAW's actual scan locations, plugin versions and project references before relocating or removing a duplicate. A copy that appears redundant in one DAW may be required by another.
   - Keep a restorable copy until affected projects and plugin discovery have been checked in their respective DAWs.
3. **Sound Fidelity Preservation on VST2 ➔ VST3 Migrations**:
   - In Ableton Live projects, VST2 `<Buffer>` and VST3 `<ProcessorState>` can hold vendor-specific state. Compression and structure vary by plugin.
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
- Check the DAW's configured and standard VST3 scan locations before choosing which copy to retain. Studio One / Studio Pro may depend on a standard VST3 location even when Live finds a custom directory.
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

The bundled script creates `.als.bak_upg` only if it does not already exist. A central copy is created only when `--backup-dir` is supplied, and uses the project basename, so same-named projects can overwrite one another. For repeated or batch work, create distinct timestamped backups preserving relative paths before running it. XML parsing alone does not verify plugin state or playback.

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

Before replacement, inventory each instance, its saved state, configured parameters, automation targets and envelopes. Stage conversions separately and compare plugin identities, parameter mappings and unchanged project structure. Load each resulting preset in the target plugin, check relevant values and render representative audio. Verify automation and playback in the DAW when possible. A successful load, nonzero render or byte match by itself does not establish identical sound or automation. Preserve original states and project backups.

The included extraction script targets VST2 buffers and wraps the raw state in FXP; it does not automatically convert every instance into a working Serum 2 project or prove that all parameters and external assets are preserved.

For Serum 1 to Serum 2, check the target plugin's Serum 1 compatibility mode and preserve both VST3 component and controller state. Match configured automation by verified parameter IDs and behavior, including effect-specific proxy mappings, rather than by label or list position alone. Stop on unmapped controls. Compare the reloaded state with the staged preset, document numerical tolerances and inspect remaining differences, including embedded wavetable data. The prior 152-preset batch loaded and rendered in an independent host, but one preset retained wavetable differences after tolerance checks and the projects were not individually played in Live during that validation.

Before deploying staged project changes, compare each source file's hash with its backed-up version, then confirm the deployed files match the verified staged copies. If the source has changed or has unsaved DAW edits, resolve that state before replacing it.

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
  - Resolve the installed plugin path or use a supported dynamic lookup: `vst~ "B:/VST3/Plugin.vst3"`.
  - Set `parameter_enable: 1` on all UI knobs (`live.dial`, `live.slider`, `live.tab`) to enable Live parameter automation.
  - Set parameter properties: `_parameter_shortname`, `_parameter_longname`, `_parameter_range`, and `_parameter_unitstyle`.
- **Target Location**:
  - Deploy `.amxd` to `B:\AL\Ableton\User Library\Presets\Audio Effects\Max Audio Effect\` and `B:\AL\Ableton\User Library\Device\`.

Test each wrapper in Live for plugin loading, parameter mapping, automation, state persistence and reopening. When editing binary `.amxd` containers, preserve their chunk offsets and length fields; a parseable patch alone does not prove a working device.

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

The bundled converter changes references and paths; it does not establish that AU state, plugin IDs or automation translate correctly. Validate each plugin-specific mapping and state in the target DAW.

### Studio One / Studio Pro Song Migration

For compatible ZIP-based `.song` files, inspect the archive and retain all unrelated entries. Device references and preset paths may appear in `Devices/audiomixer.xml`, with automation identities in `Song/song.xml`. AU preset state and VST2/VST3 state are plugin-specific; do not assume a generic identity or state conversion works. Use verified mappings and actual target-plugin state where available, stage a separate copy, check archive integrity and changed identities, then open the song in the target DAW to verify missing devices, settings, automation, media and playback. The included scripts target `.als`; no general-purpose `.song` converter is bundled.
