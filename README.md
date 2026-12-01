# ![Audio Plugin Manager for Ableton Live](assets/audio-plugin-manager.png)

<p align="center">
  <a href="#繁體中文"><strong>繁體中文</strong></a> ·
  <a href="#简体中文"><strong>简体中文</strong></a> ·
  <a href="#english"><strong>English</strong></a> ·
  <a href="#日本語"><strong>日本語</strong></a>
</p>

<p align="center">
  <a href="SKILL.md">Skill guide</a> ·
  <a href="scripts/">Python scripts</a> ·
  <a href="references/">Technical references</a>
</p>

| Audit plugins | Migrate Live Sets | Recover presets |
| --- | --- | --- |
| Find duplicates and check plugin use in projects. | Upgrade supported plugins and update sample paths across Windows and macOS. | Extract `.fxp` presets from supported VST2 device states. |
| [Audit script](scripts/audit_plugins.py) | [Upgrade script](scripts/batch_upgrade_als.py) · [OS converter](scripts/cross_os_converter.py) | [FXP extraction script](scripts/extract_fxp_chunk.py) |

## 繁體中文

Audio Plugin Manager 是一套以 Ableton Live（`.als`）專案為主的 AI 技能與 Python 工具。它能盤點 VST2、VST3 和 CLAP 音訊外掛、比對專案中的外掛使用情況、找出重複安裝，並協助整理長期累積的外掛庫。

- **升級與搬移專案**：批次更新已有對應規則的舊版裝置。從 macOS 搬到 Windows 或反向搬移時，可檢查並重寫取樣檔案路徑，並依既有對應表將部分 Audio Unit（AU）裝置換成 VST3。
- **救回預設與封存外掛**：從支援的 VST2 裝置狀態匯出 `.fxp` 預設。把退役外掛移到封存磁碟時，記錄原始路徑以便還原。
- **整合 Max for Live**：提供以 `vst~` 將 VST2／VST3 包裝為 `.amxd` 裝置的做法，讓常用參數能直接在 Live 裝置面板上操作和自動化。

動手前請先備份專案並檢查範例路徑。搬移或升級後，請在 Ableton Live 開啟專案，確認外掛、預設、取樣檔和自動化都正確，再核對播放結果。

## 简体中文

Audio Plugin Manager 是一套面向 Ableton Live 工程（`.als`）的 AI 技能和 Python 工具。它可以扫描 VST2、VST3 和 CLAP 音频插件，核对工程中的插件使用情况，并找出重复安装的插件。

- **升级和迁移工程**：批量升级迁移规则涵盖的旧版插件。在 Windows 和 macOS 之间迁移时，可检查或改写采样文件路径，并按照映射表将部分 Audio Unit（AU）设备替换为 VST3。
- **恢复预设和归档插件**：从受支持的 VST2 设备状态中导出 `.fxp` 预设。将停用的插件移到归档磁盘，并记录原始路径，便于恢复。
- **集成 Max for Live**：介绍如何使用 `vst~` 将 VST2 或 VST3 插件封装为 `.amxd` 设备，以便在 Live 的设备面板上操作常用参数并为其设置自动化。

开始前请备份工程并检查示例中的路径。迁移或升级后，请在 Ableton Live 中打开工程，检查插件、预设、采样文件和自动化，并试听确认。

## English

Audio Plugin Manager is an AI agent skill and a set of Python tools for maintaining audio plugins and Ableton Live Sets (`.als`). It inventories VST2, VST3, and CLAP plugins, cross-checks their use in projects, and flags duplicate installations.

- **Upgrade and move Live Sets.** Batch-upgrade plugin versions covered by the migration rules. Check or rewrite sample paths for Windows and macOS, and map selected Audio Unit (AU) devices to VST3.
- **Recover presets and archive plugins.** Extract `.fxp` presets from supported VST2 device states. Move retired plugins to archive storage and keep a record of their original paths for restoration.
- **Integrate with Max for Live.** Follow the `vst~` workflow to wrap a VST2 or VST3 plugin as an `.amxd` device and expose frequently used controls to Live automation.

Back up your Live Sets and review the example paths before running scripts. After a migration, open the Set in Live and verify the plugins, presets, samples, and automation before checking playback.

## 日本語

Audio Plugin Manager は、Ableton Live の Live セット（`.als`）とオーディオプラグインを管理するための AI エージェント向けスキルと Python ツール集です。VST2、VST3、CLAP のインストール状況を調べ、プロジェクトでの使用状況と照合して、重複インストールを確認できます。

- **Live セットの更新・移行**：移行ルールが用意されているプラグインを一括更新できます。Windows と macOS の間で移行する際は、サンプルファイルのパスを確認・書き換え、対応表にある一部の Audio Unit（AU）デバイスを VST3 に置き換えられます。
- **プリセットの復元とプラグインの保管**：対応する VST2 デバイスの保存データから `.fxp` プリセットを抽出できます。使わなくなったプラグインを別のドライブへ移し、復元に必要な元のパスを記録できます。
- **Max for Live との連携**：`vst~` で VST2／VST3 を `.amxd` デバイスに組み込み、よく使うパラメーターを Live のデバイスパネルで操作・オートメーションする手順を紹介します。

作業前に Live セットをバックアップし、サンプルコマンドのパスを確認してください。移行後は Live でセットを開き、プラグイン、プリセット、サンプル、オートメーションと再生結果を確認してください。

---

Ableton Live and Max for Live are trademarks of Ableton AG.
