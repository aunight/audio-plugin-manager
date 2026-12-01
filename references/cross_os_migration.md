# Cross-OS (macOS ↔ Windows) Ableton Live Project & Plugin Migration

## Overview
Moving Ableton Live (`.als`) projects between macOS and Windows frequently causes two major issues:
1. **Broken Media Paths ("Missing Media Files")**: Different filesystem path conventions (Windows drive letters `B:/` vs macOS POSIX `/Users/...` or `/Volumes/...`).
2. **Platform-Exclusive Plugin Formats (AudioUnit / AU)**: macOS-only `AudioUnit` (`.component`) instances will fail to load on Windows, showing red disabled banners.

---

## 1. Path Storage in Ableton Live XML

Ableton stores audio file references inside `<FileRef>` nodes:
```xml
<FileRef>
  <Path Value="B:/Abelton Live/Project/Samples/Imported/kick.wav" />
  <RelativePathType Value="3" />
  <RelativePath>
    <PathElement Value="Samples" />
    <PathElement Value="Imported" />
    <PathElement Value="kick.wav" />
  </RelativePath>
  <Type Value="1" />
  <LivePackName Value="" />
  <LivePackId Value="" />
  <OriginalFileSize Value="1494260" />
  <OriginalCrc Value="20797" />
</FileRef>
```

### The Rule for 100% Cross-Platform Audio Paths:
- **Project-Relative Paths**: If the audio file resides inside the project folder (e.g., `Samples/Imported/` or `Samples/Recorded/`), Ableton Live prioritizes `<RelativePath>`.
- **Absolute Paths**: When samples are loaded from external libraries (e.g. `D:/Splice/` on Windows vs `/Users/name/Splice/` on Mac), `<Path Value="..." />` contains the absolute path.
- **Conversion Strategy**:
  - `Windows ➔ Mac`: Convert drive prefixes (`B:/Abelton Live/` ➔ `/Volumes/DriveB/Abelton Live/` or `/Users/<user>/Music/...`).
  - `Mac ➔ Windows`: Convert POSIX roots (`/Volumes/...` or `/Users/...` ➔ `B:/...`).

---

## 2. AudioUnit (AU) vs VST3 Platform Discrepancy

| Plugin Format | macOS | Windows | Cross-Platform Safe? |
| :--- | :---: | :---: | :---: |
| **VST3 (.vst3)** | ✅ | ✅ | **YES (Industry Standard)** |
| **CLAP (.clap)** | ✅ | ✅ | **YES (Modern Open Standard)** |
| **VST2 (.dll / .vst)** | ⚠️ (Deprecated) | ⚠️ (Deprecated) | Partial (Architecture-dependent) |
| **AudioUnit (AU / .component)** | ✅ | ❌ | **NO (Mac Only)** |

### AudioUnit XML Structure in `.als`:
```xml
<PluginDesc>
  <AudioUnitPluginInfo Id="...">
    <PlugName Value="Serum" />
    <Manufacturer Value="Xfer Records" />
    <SubType Value="1483109208" />
    <Type Value="1635085685" />
    ...
  </AudioUnitPluginInfo>
</PluginDesc>
```

### Conversion Rule:
To make an AU-based Mac project open cleanly on Windows:
1. Replace `<AudioUnitPluginInfo>` with equivalent cross-platform `<Vst3PluginInfo>`.
2. Map the vendor's Class ID (e.g. FabFilter, Xfer, Soundtoys, Valhalla).
3. If parameter chunks differ, export/import standard vendor `.fxp` or `.vstpreset` files.
