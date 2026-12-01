# Ableton Live XML (.als) Plugin Architecture

## File Container
Ableton Live `.als` files are GZIP-compressed XML documents.
To read and modify them programmatically in Python:
```python
import gzip
import xml.etree.ElementTree as ET

with gzip.open(als_path, "rb") as f:
    xml_data = f.read()

root = ET.fromstring(xml_data)

# Re-saving with gzip:
out_xml = ET.tostring(root, encoding="utf-8", xml_declaration=True)
with gzip.open(out_path, "wb") as f:
    f.write(out_xml)
```

## Plugin Storage Hierarchy

```
<MidiTrack> or <AudioTrack>
  └── <DeviceChain>
        └── <DeviceView> / <MainSequencer> / <DeviceChain>
              └── <PluginDevice Id="...">
                    ├── <PluginDesc>
                    │     ├── <VstPluginInfo>    (VST2)
                    │     └── <Vst3PluginInfo>   (VST3)
                    └── <ParameterList>
```

### 1. VST2 Structure (`<VstPluginInfo>`)
```xml
<VstPluginInfo Id="...">
  <PlugName Value="Kickstart 2" />
  <UniqueId Value="1129204530" />
  <Path Value="B:/VST2/Kickstart 2.dll" />
  <Preset>
    <VstPreset Id="...">
      <Buffer>
        <!-- Hex-encoded zlib-compressed VST2 chunk data (FXB/FXP) -->
      </Buffer>
    </VstPreset>
  </Preset>
</VstPluginInfo>
```

#### VST2 Buffer Structure:
- Hex-encoded representation of a Zlib-compressed binary stream (`78 01 ...` or `78 9C ...`).
- When uncompressed, contains the plugin's raw state (typically 172,736 bytes for Serum, or opaque chunks for FabFilter/Cableguys).
- Wrapping this raw byte array with a 60-byte standard VST2 FXP header produces a 100% valid `.fxp` preset file.

### 2. VST3 Structure (`<Vst3PluginInfo>`)
```xml
<Vst3PluginInfo Id="...">
  <Name Value="Serum 2" />
  <Uid>
    <Fields.0 Value="1448297816" />
    <Fields.1 Value="1718833267" />
    <Fields.2 Value="1701999981" />
    <Fields.3 Value="540147712" />
  </Uid>
  <DeviceType Value="1" />
  <Preset>
    <Vst3Preset Id="...">
      <ProcessorState>
        <!-- Hex-encoded IBStream / Zstandard or vendor-specific stream -->
      </ProcessorState>
      <ControllerState>
        <!-- Hex-encoded GUI / controller parameter stream -->
      </ControllerState>
    </Vst3Preset>
  </Preset>
</Vst3PluginInfo>
```

## Upgrading Rules & Constraints
1. **VST2 to VST2 (In-Family Upgrade)**:
   - Safe to perform directly in XML if the newer plugin supports backward-compatible chunk loading (e.g. ShaperBox 2 -> 3, Kickstart 1 -> 2, Pro-C 2 -> 3, Saturn 1 -> 2).
   - Must update `PlugName`, `UniqueId`, and `Path` consistently.
2. **VST3 to VST3 (In-Family Upgrade)**:
   - For modular suites (e.g. iZotope RX 11 -> RX 12), update `<Name Value="..." />` tags within `<Vst3PluginInfo>`.
3. **VST2 to VST3 (Cross-Architecture Migration)**:
   - VST2 `<Buffer>` and VST3 `<ProcessorState>` use incompatible stream protocols.
   - Replacing VST2 with VST3 directly in XML without extracting presets will cause the plugin to revert to an empty/default state.
   - **Protocol**: Always extract the VST2 `<Buffer>` chunk to standard `.fxp` files before replacing `<PluginDesc>` nodes with the VST3 template.
