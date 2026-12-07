# ![Audio Plugin Manager for Ableton Live](assets/audio-plugin-manager.png)

<p align="center">
  <img alt="Skill: AI agent" src="https://img.shields.io/badge/Skill-AI%20agent-167c6a?style=flat-square&logo=googlegemini&logoColor=8be9d2">
  <img alt="Language: Python 3" src="https://img.shields.io/badge/Language-Python%203-286192?style=flat-square&logo=python&logoColor=ffdb58">
  <img alt="DAW: Ableton Live" src="https://img.shields.io/badge/DAW-Ableton%20Live-275b62?style=flat-square&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyByb2xlPSJpbWciIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48dGl0bGU%2BQWJsZXRvbiBMaXZlPC90aXRsZT48cGF0aCBkPSJNMCA2LjR2MTEuMmgxLjZWNi40em0zLjIgMHYxMS4yaDEuNlY2LjR6bTMuMiAwdjExLjJIOFY2LjR6bTMuMiAwdjExLjJoMS42VjYuNHptMy4yIDBWOEgyNFY2LjR6bTAgMy4ydjEuNkgyNFY5LjZ6bTAgMy4ydjEuNkgyNHYtMS42em0wIDMuMnYxLjZIMjRWMTZ6Ii8%2BPC9zdmc%2B&logoColor=8de4c9">
  <img alt="DAW: Studio Pro" src="https://img.shields.io/badge/DAW-Studio%20Pro-315b92?style=flat-square&logo=data%3Aimage%2Fpng%3Bbase64%2CiVBORw0KGgoAAAANSUhEUgAAACAAAAAgCAYAAABzenr0AAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAAAJcEhZcwAADsMAAA7DAcdvqGQAAAlpSURBVFhHjZd7VFVlGof3OfvsiyaXw%2BF%2BFxAQRUUucpc7HEA5IKKIeRfvmpqYmuQNTVBBRQ1KrcQyW6Njk4mmadlYTjmrppXmTIlNzZpp%2BqM%2FZmbVWlPrmfXtrYlIk3utd3HO9%2B3v%2FT3v7333YW1J6nWpWQ0WNWddiZq%2F6YhW3HJLK9%2F7o%2BY6iDbxZbS619Bnnkevv4K%2B8CP0pZ%2BhL%2F%2FCjGU30Rd9hF7%2FPvqMC8a9xhlxtmzvj1pxc4%2Bav%2FGoOnZtiZq5ytJb8%2BdLHbMoUE1f%2FpaavRo19ym0wm1opW1o4zvQqrvQak%2BgT%2BtGn%2F0O%2BvwP0Bf%2FCX3pdfSlN9AXf2KuzbmMPv0sWu1J80xFB1ppK1rhVtTcRtSsBtS0ZRfUlAWB94uPnumvJtd%2FoaYuRs1YgZq9BjV%2FI1pxM1r5XrTKg2g1woVTaNPfRJ99GX3eVfT5H6LPv2Z%2BFuIzzpvV1xwzz4izIkfeRtTsJ1DTH0NNWYCaOOe2mjAtyBSPr5HUkXXn1IQZqElzUccsMiHGrkXL34RW0oI2bh9a5SHT1im%2FRZt2xhDTZ11Cn3URfeYFtGndaFNO3RE%2FZJ4paUHN32QWlL78jvhs1FGPoo6YfFEdNsEiKXGVBeqwarFgbogbxiwwafs64XoWbcIRtEnHDZt1IShcEZaLNWG76znR934qn486eibqyDrU%2BBrUYVUoQytKJCW6tEuJKUcZ6kIdLkBqUROmoybXo6YtQc1sQMttNPqoOXeilbejVXSiVR5Gq3oBbcILaFWHTbjyfWjOXb16vgo1dYnpbMI01PhJhrA6dDxKdCnKkOKjkhKR16NEFogvKDFlgsoEEaSCWNhmuPEEmhjOgiazOucuBgiby3abg1bcYkLmbri%2F3yKHKGrYBNTYcajRJRh6Ebkog7N7JCU07QclLAMlPNtcjCpAiXai9gZJFCDzxQQbVbmXteE94TCOyufwrn6egUVPo%2BasM6f8PuEpGO0VwqLAyDxTJzQDJSQVJTjlJ0kJTEAJHI0SlCQWUELTUMKzUAbnoEbmGweFZYZ9CTOwO1sIqOnCx9WBV%2FluHBX78XF1MlBULdomhOMnG6KGq6LawTkYRYakoAQlogQkoPiPRPGPR1J8YhkYkYPb8Ano4ia%2F4caGzS8et7DRpDvrCBhRiBKZjz33ScKnn8Z33F68y1rxKtqKo3QnPuVt%2BLmeYUDSbNQ4lyGaVjadHNdMszBDdKSZ22coik8Minc0bnEupMDSHYTWdBHseoZg1wG8M1cQnVhIx8EjnDl3gebWdt774I8MGl5NxKw3Cao%2BjF95G47CzQaQo3AL3sXb8C1rw3%2F8PvSYMmyBo40zVVPrEQUago4oFPtgFM8wFM9QPEfWGppS1NyLhE58kUBnMyFFjew4dIZbX31DVf1GbG7%2BKB6BfHqzx4ALm3Icf2cLPoVbsGc3YM96HK%2FcdXjnNeJb8jT%2BZa34FW8jNr2Cv371NZqXKaZ4BKO4%2B2Mb5IttkB8%2BWSsZPPUkongpcs4FgsfvJXHCU3x84zaXrt4grnqnARVQtIW00lm8eeU6gc4WQoufwje%2FEc%2FkeuypC7GnLcYrcwWO7FX4FmzEr6gJ37xGGncfZ3t7F%2B6xZTwSlo4y0IFNd0f1CCKwZDtR9W8TXHEAv%2BwGpIiZ3QSVbOMf337HsdPvEVy8idCJLxBW00Vg2S52Hu7m5q2%2Fce2Tz3l0RSvucS6jdx6j6rAnzcaeNAuvlHocaUtwpC7CkbqAK9c%2BI2vqVkPMaG3FPjLqnmZtezfhU08QXnuMgPwN%2BGatRIqa8xahNS%2BSOWMvgcVbCansJGzyy8TXdXLx%2FU%2F5%2FvsfmLXuECubDvPG%2BXe5%2FO4V1mxqxS3GicewSgJGuWhqP05IyiQ273mZts5jXP%2Fzl9Sv6%2BDcux9z7dMeGg%2BcZdn2E1y8eoOIyj0EOVsIKt2Bb8YypJDx7YRU7DNERQg6EYOr9pM2eTO3v%2F4Wv7ENrN%2FxPPue7eKVk2fJrZjJ9rYOjp56m1dOvsG%2F%2Fv0f5q%2FczInTlyisW8P%2Bo2d5cs8pui99yJ4XuxlRs4PfnPuQP3x0k7nrD%2BOX9TiOhEexD61Aslms2CwWFGUgntFOQqs6Ca99xbCtqeN12p4%2Fg6%2Foc%2BIMTl94j60793P01dcpnbwIcdXVP871m5%2BzcHUzG1qeY03TftbvftWYo6sf%2F4UFq5t59cwVxs9rpuerb1jd3IV3yjz8sxsIyFuPJEsSvcNmteERVUBIzgr%2B%2Fs%2FvSHStxTdzOZ5xFTS2vkTj1t14xRQSNKKEBctW80hYBk2tB6lb2MiR479j%2BzMneOPydWrnrqa9vZ1nOzsZNWIEsmQhL6%2BQ0llb8MtZg0%2FqIuzDKh8EuBtLFi%2Fm9OkzDApKxiMyH48hxXjElOIRW4anGMLYUtyji3GPKsQ9qgCvUXVG4qCyXcZ32SojW6xmUb1zW6y4Dx6L39jVOEZP%2F2WArU1NjElONg6LFtkssuHOoJAx2OMnGo6Iv14JU42eioT2%2BGp0j2Bssg2bVTbP9QX4GURmUHDKLwPcjXsAVjOprGCzqej2cNzCs3ALz2SAVwQ2m4ZNVg1IU9yKTfo%2FAHfi4QBEorsAQuAOhCF6N4S4WL9P3ATom%2FOhAazpj2EdfwCbezCWmmNYy%2FciB49Bji1HjqtCDkrCmjwPa%2FUR5KgiA846dq0BYM1chaX2BPKQkgfyPjSAZc47WJPqjUqseRuQQ9OQ4yqxZiw3hOSYMqwVHcgBI7HM%2F8Co3jK9Gzk4BavrIDb1ESzz3n8gb1%2BA%2F%2FZdvBvWIcVY5v4e2R5xDyCyEOu4%2FVgrDyKHZ5sAcZVY6q%2FcA%2FAbjqXuNcMhsd43b6%2F4SQDc6mfDBEiux5q6FNliQQ7LxOYeZNqcvhxr2lLjsxztxJrZgOyINqyX4ycZQ2u4U7AF2Tfugby94ksB0NXPxgNxd6iMXuueyF6RyP4jzYFTBxmCNreAO4%2Ferw%2FfnXhJABT1s9FvGLMgqk9ZgDVxtjGAtgF2Y%2BDE%2F3lrxgpsmvuvPnq9okQAiDjfz%2BYDYQCInvsNNyGcO82JT5pr2h6ehewT%2B7AAF2RJMt8TZUkKkCXpi35uejCGVpqtiKtEHlqBbaADeVg18ugZWFMWPqz9PbIk3f9%2BKBYexom71d37oekd9%2Fb7nusVF2VJMt8L%2B17CElmSisVwyJJ0Wzwm%2FYv3B3D%2Ffq9zIofIJXI6f7b9zvU%2FJGYsz%2BNBDskAAAAASUVORK5CYII%3D">
  <img alt="Formats: VST2, VST3 and CLAP" src="https://img.shields.io/badge/Formats-VST2%20%7C%20VST3%20%7C%20CLAP-684d99?style=flat-square&logo=audiomack&logoColor=e0c5ff">
  <img alt="Documentation: four languages" src="https://img.shields.io/badge/Docs-4%20languages-9c5e2e?style=flat-square&logo=readthedocs&logoColor=ffd59c">
  <img alt="Tested: Antigravity desktop" src="https://img.shields.io/badge/Antigravity-Desktop%20tested-315f9d?style=flat-square&logo=google&logoColor=83c7ff">
  <img alt="Tested: Codex desktop" src="https://img.shields.io/badge/Codex-Desktop%20tested-146e5d?style=flat-square&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyByb2xlPSJpbWciIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48dGl0bGU%2BT3BlbkFJPC90aXRsZT48cGF0aCBkPSJNMjIuMjgxOSA5LjgyMTFhNS45ODQ3IDUuOTg0NyAwIDAgMC0uNTE1Ny00LjkxMDggNi4wNDYyIDYuMDQ2MiAwIDAgMC02LjUwOTgtMi45QTYuMDY1MSA2LjA2NTEgMCAwIDAgNC45ODA3IDQuMTgxOGE1Ljk4NDcgNS45ODQ3IDAgMCAwLTMuOTk3NyAyLjkgNi4wNDYyIDYuMDQ2MiAwIDAgMCAuNzQyNyA3LjA5NjYgNS45OCA1Ljk4IDAgMCAwIC41MTEgNC45MTA3IDYuMDUxIDYuMDUxIDAgMCAwIDYuNTE0NiAyLjkwMDFBNS45ODQ3IDUuOTg0NyAwIDAgMCAxMy4yNTk5IDI0YTYuMDU1NyA2LjA1NTcgMCAwIDAgNS43NzE4LTQuMjA1OCA1Ljk4OTQgNS45ODk0IDAgMCAwIDMuOTk3Ny0yLjkwMDEgNi4wNTU3IDYuMDU1NyAwIDAgMC0uNzQ3NS03LjA3Mjl6bS05LjAyMiAxMi42MDgxYTQuNDc1NSA0LjQ3NTUgMCAwIDEtMi44NzY0LTEuMDQwOGwuMTQxOS0uMDgwNCA0Ljc3ODMtMi43NTgyYS43OTQ4Ljc5NDggMCAwIDAgLjM5MjctLjY4MTN2LTYuNzM2OWwyLjAyIDEuMTY4NmEuMDcxLjA3MSAwIDAgMSAuMDM4LjA1MnY1LjU4MjZhNC41MDQgNC41MDQgMCAwIDEtNC40OTQ1IDQuNDk0NHptLTkuNjYwNy00LjEyNTRhNC40NzA4IDQuNDcwOCAwIDAgMS0uNTM0Ni0zLjAxMzdsLjE0Mi4wODUyIDQuNzgzIDIuNzU4MmEuNzcxMi43NzEyIDAgMCAwIC43ODA2IDBsNS44NDI4LTMuMzY4NXYyLjMzMjRhLjA4MDQuMDgwNCAwIDAgMS0uMDMzMi4wNjE1TDkuNzQgMTkuOTUwMmE0LjQ5OTIgNC40OTkyIDAgMCAxLTYuMTQwOC0xLjY0NjR6TTIuMzQwOCA3Ljg5NTZhNC40ODUgNC40ODUgMCAwIDEgMi4zNjU1LTEuOTcyOFYxMS42YS43NjY0Ljc2NjQgMCAwIDAgLjM4NzkuNjc2NWw1LjgxNDQgMy4zNTQzLTIuMDIwMSAxLjE2ODVhLjA3NTcuMDc1NyAwIDAgMS0uMDcxIDBsLTQuODMwMy0yLjc4NjVBNC41MDQgNC41MDQgMCAwIDEgMi4zNDA4IDcuODcyem0xNi41OTYzIDMuODU1OEwxMy4xMDM4IDguMzY0IDE1LjExOTIgNy4yYS4wNzU3LjA3NTcgMCAwIDEgLjA3MSAwbDQuODMwMyAyLjc5MTNhNC40OTQ0IDQuNDk0NCAwIDAgMS0uNjc2NSA4LjEwNDJ2LTUuNjc3MmEuNzkuNzkgMCAwIDAtLjQwNy0uNjY3em0yLjAxMDctMy4wMjMxbC0uMTQyLS4wODUyLTQuNzczNS0yLjc4MThhLjc3NTkuNzc1OSAwIDAgMC0uNzg1NCAwTDkuNDA5IDkuMjI5N1Y2Ljg5NzRhLjA2NjIuMDY2MiAwIDAgMSAuMDI4NC0uMDYxNWw0LjgzMDMtMi43ODY2YTQuNDk5MiA0LjQ5OTIgMCAwIDEgNi42ODAyIDQuNjZ6TTguMzA2NSAxMi44NjNsLTIuMDItMS4xNjM4YS4wODA0LjA4MDQgMCAwIDEtLjAzOC0uMDU2N1Y2LjA3NDJhNC40OTkyIDQuNDk5MiAwIDAgMSA3LjM3NTctMy40NTM3bC0uMTQyLjA4MDVMOC43MDQgNS40NTlhLjc5NDguNzk0OCAwIDAgMC0uMzkyNy42ODEzem0xLjA5NzYtMi4zNjU0bDIuNjAyLTEuNDk5OCAyLjYwNjkgMS40OTk4djIuOTk5NGwtMi41OTc0IDEuNDk5Ny0yLjYwNjctMS40OTk3WiIvPjwvc3ZnPg%3D%3D&logoColor=8be8ca">
  <img alt="Claude Code: untested" src="https://img.shields.io/badge/Claude%20Code-Untested-a1533e?style=flat-square&logo=claude&logoColor=ffd1ba">
</p>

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

### 安裝與開始使用

已在 Antigravity 桌面版與 Codex 桌面版測試。Claude Code 支援 SKILL.md 技能，理論上也可使用，目前尚未實測。其他支援載入 SKILL.md 技能的 AI 工具理論上也可使用，目前尚未測試。

1. 安裝 Git 和 Python 3，並在終端機確認 `git --version` 與 `python --version` 可執行。附帶的 Python 腳本使用標準函式庫。
2. 在 Windows PowerShell 下載技能。以下位置與技能文件中的範例路徑一致。

   ```powershell
   New-Item -ItemType Directory -Force D:/Skills
   git clone https://github.com/aunight/audio-plugin-manager.git D:/Skills/audio-plugin-manager
   ```

3. 依使用的 AI 工具設定技能目錄，讓它能讀取 `D:/Skills/audio-plugin-manager/SKILL.md`，接著重新載入技能或開啟新對話。技能安裝位置與載入方式依工具而異。
4. 請 AI 助理使用 audio-plugin-manager 協助盤點或搬移外掛。也可以直接執行腳本查看參數。

   ```powershell
   python D:/Skills/audio-plugin-manager/scripts/batch_upgrade_als.py --help
   python D:/Skills/audio-plugin-manager/scripts/cross_os_converter.py --help
   python D:/Skills/audio-plugin-manager/scripts/extract_fxp_chunk.py --help
   ```

執行前請依自己的環境調整路徑。`scripts/audit_plugins.py` 的掃描資料夾目前寫在檔案內，請先修改 `plugin_dirs` 和 `projects_dir`。完整流程與範例請見 [SKILL.md](SKILL.md)。

### 實測狀態與免責聲明

- **批次升級與跨系統搬移**：作者先前已實測這兩項流程，測試過的專案皆可正常使用。其他外掛版本與專案組合尚未全面驗證。
- **自動備份**：升級前會自動在原始 `.als` 旁建立 `.als.bak_upg`，跨系統轉換前則建立 `.als.bak_os`。同名備份已存在時會保留原檔。升級時若加上 `--backup-dir`，會額外將本次處理前的 `.als` 複製到指定資料夾。自動備份涵蓋 `.als`，操作前請另外備份整個專案資料夾與外部素材。
- **Serum 1 → Serum 2 預設**：可將 Ableton Live 內 Serum 1（VST2）的預設匯出為 `.fxp`，供 Serum 2 載入。匯出會保留讀取到的原始預設資料。先前 152 個預設曾在獨立 VST3 宿主載入並渲染，該次驗證未逐一在 Live 播放專案。載入後請核對參數與播放結果，並確認自訂波表或其他外部素材可用。
- **Studio One／Studio Pro**：技能涵蓋外掛搬移、重新掃描與相容的 `.song` 專案遷移檢查，包括外掛狀態、裝置識別、自動化與素材。本儲存庫附帶的專案轉換腳本處理 Ableton Live `.als`，`.song` 轉換需依外掛與專案個別處理。移除重複外掛前，請先核對各 DAW 的掃描位置與專案引用。
- **Max for Live**：外掛封裝尚未全面實證。介面、參數映射或自動化可能因外掛而異，建議先在專案副本中測試。

本工具依現況提供。部分功能可能出現相容性問題，使用者須自行確認變更及播放結果。

相容性參考：[Xfer Records 的 Serum 2 升級說明](https://support.xferrecords.com/article/58-how-to-upgrade-from-serum-1-to-serum-2)。

## 简体中文

Audio Plugin Manager 是一套面向 Ableton Live 工程（`.als`）的 AI 技能和 Python 工具。它可以扫描 VST2、VST3 和 CLAP 音频插件，核对工程中的插件使用情况，并找出重复安装的插件。

- **升级和迁移工程**：批量升级迁移规则涵盖的旧版插件。在 Windows 和 macOS 之间迁移时，可检查或改写采样文件路径，并按照映射表将部分 Audio Unit（AU）设备替换为 VST3。
- **恢复预设和归档插件**：从受支持的 VST2 设备状态中导出 `.fxp` 预设。将停用的插件移到归档磁盘，并记录原始路径，便于恢复。
- **集成 Max for Live**：介绍如何使用 `vst~` 将 VST2 或 VST3 插件封装为 `.amxd` 设备，以便在 Live 的设备面板上操作常用参数并为其设置自动化。

开始前请备份工程并检查示例中的路径。迁移或升级后，请在 Ableton Live 中打开工程，检查插件、预设、采样文件和自动化，并试听确认。

### 安装和开始使用

已在 Antigravity 桌面版和 Codex 桌面版测试。Claude Code 支持 SKILL.md 技能，理论上也可使用，目前尚未实测。其他支持加载 SKILL.md 技能的 AI 工具理论上也可使用，目前尚未测试。

1. 安装 Git 和 Python 3，在终端确认 `git --version` 和 `python --version` 能够运行。附带的 Python 脚本使用标准库。
2. 在 Windows PowerShell 中下载技能。以下位置与技能文档中的示例路径一致。

   ```powershell
   New-Item -ItemType Directory -Force D:/Skills
   git clone https://github.com/aunight/audio-plugin-manager.git D:/Skills/audio-plugin-manager
   ```

3. 根据所用 AI 工具设置技能目录，使其能够读取 `D:/Skills/audio-plugin-manager/SKILL.md`，然后重新加载技能或开启新对话。安装位置和加载方式因工具而异。
4. 请 AI 助手使用 audio-plugin-manager 协助盘点或迁移插件。也可以直接运行脚本查看参数。

   ```powershell
   python D:/Skills/audio-plugin-manager/scripts/batch_upgrade_als.py --help
   python D:/Skills/audio-plugin-manager/scripts/cross_os_converter.py --help
   python D:/Skills/audio-plugin-manager/scripts/extract_fxp_chunk.py --help
   ```

运行前请根据自己的环境调整路径。`scripts/audit_plugins.py` 的扫描目录目前写在文件中，请先修改 `plugin_dirs` 和 `projects_dir`。完整流程和示例请参阅 [SKILL.md](SKILL.md)。

### 测试状态与免责声明

- **批量升级和跨系统迁移**：作者此前已实际测试这两项流程，测试过的工程均可正常使用。其他插件版本和工程组合尚未得到全面验证。
- **自动备份**：升级前会自动在原始 `.als` 旁创建 `.als.bak_upg`，跨系统转换前则创建 `.als.bak_os`。如果同名备份已经存在，会保留原有备份。升级时加上 `--backup-dir`，会额外将本次处理前的 `.als` 复制到指定文件夹。自动备份覆盖 `.als` 文件，操作前请另外备份整个工程文件夹及外部素材。
- **Serum 1 → Serum 2 预设**：可将 Ableton Live 中 Serum 1（VST2）的预设导出为 `.fxp`，供 Serum 2 加载。导出会保留读取到的原始预设数据。此前 152 个预设曾在独立 VST3 宿主中加载并渲染，该次验证未逐一在 Live 中播放工程。加载后请核对参数和播放效果，并确认自定义波表或其他外部素材可用。
- **Studio One／Studio Pro**：技能涵盖插件迁移、重新扫描及兼容的 `.song` 工程迁移检查，包括插件状态、设备标识、自动化和素材。本仓库附带的工程转换脚本处理 Ableton Live `.als`，`.song` 转换需根据插件和工程分别处理。移除重复插件前，请先核对各 DAW 的扫描位置和工程引用。
- **Max for Live**：插件封装尚未得到全面验证。界面、参数映射或自动化可能因插件而异，建议先在工程副本中测试。

本工具按现状提供。部分功能可能出现兼容性问题，使用者需自行确认修改和播放效果。

兼容性参考：[Xfer Records 的 Serum 2 升级说明](https://support.xferrecords.com/article/58-how-to-upgrade-from-serum-1-to-serum-2)。

## English

Audio Plugin Manager is an AI agent skill and a set of Python tools for maintaining audio plugins and Ableton Live Sets (`.als`). It inventories VST2, VST3, and CLAP plugins, cross-checks their use in projects, and flags duplicate installations.

- **Upgrade and move Live Sets.** Batch-upgrade plugin versions covered by the migration rules. Check or rewrite sample paths for Windows and macOS, and map selected Audio Unit (AU) devices to VST3.
- **Recover presets and archive plugins.** Extract `.fxp` presets from supported VST2 device states. Move retired plugins to archive storage and keep a record of their original paths for restoration.
- **Integrate with Max for Live.** Follow the `vst~` workflow to wrap a VST2 or VST3 plugin as an `.amxd` device and expose frequently used controls to Live automation.

Back up your Live Sets and review the example paths before running scripts. After a migration, open the Set in Live and verify the plugins, presets, samples, and automation before checking playback.

### Installation and getting started

Tested with the Antigravity and Codex desktop apps. Claude Code supports SKILL.md skills and should be compatible, but has not been tested. Other AI tools that can load SKILL.md skills should also be compatible, but have not been tested.

1. Install Git and Python 3. Verify `git --version` and `python --version` in a terminal. The included Python scripts use the standard library.
2. Clone the skill in Windows PowerShell. This location matches the paths in the skill guide.

   ```powershell
   New-Item -ItemType Directory -Force D:/Skills
   git clone https://github.com/aunight/audio-plugin-manager.git D:/Skills/audio-plugin-manager
   ```

3. Configure your AI tool to read `D:/Skills/audio-plugin-manager/SKILL.md` as a skill, then reload its skills or start a new conversation. Installation and discovery vary by tool.
4. Ask the assistant to use audio-plugin-manager to audit or migrate plugins. You can also inspect the scripts' options directly.

   ```powershell
   python D:/Skills/audio-plugin-manager/scripts/batch_upgrade_als.py --help
   python D:/Skills/audio-plugin-manager/scripts/cross_os_converter.py --help
   python D:/Skills/audio-plugin-manager/scripts/extract_fxp_chunk.py --help
   ```

Adjust the example paths for your system before running anything. The scan directories in `scripts/audit_plugins.py` are currently hard-coded. Edit `plugin_dirs` and `projects_dir` first. See [SKILL.md](SKILL.md) for workflows and examples.

### Test status and disclaimer

- **Batch upgrades and cross-platform migration.** The author previously tested both workflows, and the projects tested worked as expected. Other plugin versions and project combinations still need broader testing.
- **Automatic backups.** The upgrade script creates `.als.bak_upg` next to the source Set before writing. The cross-platform converter creates `.als.bak_os`. Both scripts preserve existing sidecar backups. Pass `--backup-dir` to the upgrade script to also copy the current `.als` to a separate directory before it is changed. Back up the full project folder and external assets separately.
- **Serum 1 → Serum 2 presets.** Extract Serum 1 (VST2) presets from Ableton Live as `.fxp` files for Serum 2. The export retains the captured original preset data. In a prior test, 152 presets loaded and rendered in an independent VST3 host. Those projects were not individually played in Live during that validation. After import, check the settings, playback, and availability of custom wavetables or other external assets.
- **Studio One / Studio Pro.** The skill covers relocating and rescanning plugins and checking compatible `.song` migrations, including plugin state, device identity, automation, and media. The bundled conversion scripts target Ableton Live `.als` files. `.song` conversions require project- and plugin-specific handling. Before removing duplicates, check each DAW's scan locations and project references.
- **Max for Live.** Plugin wrapping has limited test coverage. UI, parameter mapping, and automation may vary by plugin. Test on a copy of the Set first.

This tool is provided as is. Some features may have compatibility issues. Verify the project changes and playback before relying on the result.

See [Xfer Records’ Serum 2 upgrade FAQ](https://support.xferrecords.com/article/58-how-to-upgrade-from-serum-1-to-serum-2) for preset compatibility.

## 日本語

Audio Plugin Manager は、Ableton Live の Live セット（`.als`）とオーディオプラグインを管理するための AI エージェント向けスキルと Python ツール集です。VST2、VST3、CLAP のインストール状況を調べ、プロジェクトでの使用状況と照合して、重複インストールを確認できます。

- **Live セットの更新・移行**：移行ルールが用意されているプラグインを一括更新できます。Windows と macOS の間で移行する際は、サンプルファイルのパスを確認・書き換え、対応表にある一部の Audio Unit（AU）デバイスを VST3 に置き換えられます。
- **プリセットの復元とプラグインの保管**：対応する VST2 デバイスの保存データから `.fxp` プリセットを抽出できます。使わなくなったプラグインを別のドライブへ移し、復元に必要な元のパスを記録できます。
- **Max for Live との連携**：`vst~` で VST2／VST3 を `.amxd` デバイスに組み込み、よく使うパラメーターを Live のデバイスパネルで操作・オートメーションする手順を紹介します。

作業前に Live セットをバックアップし、サンプルコマンドのパスを確認してください。移行後は Live でセットを開き、プラグイン、プリセット、サンプル、オートメーションと再生結果を確認してください。

### インストールと使い方

Antigravity と Codex のデスクトップアプリで動作確認済みです。Claude Code は SKILL.md スキルに対応しており、理論上は利用できますが、未検証です。SKILL.md スキルを読み込める他の AI ツールでも理論上は利用できますが、現時点では未検証です。

1. Git と Python 3 をインストールし、ターミナルで `git --version` と `python --version` が実行できることを確認します。付属の Python スクリプトは標準ライブラリを使用します。
2. Windows PowerShell でスキルをダウンロードします。以下の保存先はスキルガイドのサンプルパスと一致します。

   ```powershell
   New-Item -ItemType Directory -Force D:/Skills
   git clone https://github.com/aunight/audio-plugin-manager.git D:/Skills/audio-plugin-manager
   ```

3. 使用する AI ツールが `D:/Skills/audio-plugin-manager/SKILL.md` をスキルとして読み込めるように設定し、スキルを再読み込みするか新しい会話を始めます。設定方法はツールによって異なります。
4. AI アシスタントに audio-plugin-manager を使ったプラグインの調査や移行を依頼します。スクリプトの引数は直接確認することもできます。

   ```powershell
   python D:/Skills/audio-plugin-manager/scripts/batch_upgrade_als.py --help
   python D:/Skills/audio-plugin-manager/scripts/cross_os_converter.py --help
   python D:/Skills/audio-plugin-manager/scripts/extract_fxp_chunk.py --help
   ```

実行前にサンプルパスをご自身の環境に合わせて変更してください。`scripts/audit_plugins.py` の検索先はファイル内に固定されているため、`plugin_dirs` と `projects_dir` を先に編集します。詳しい手順と例は [SKILL.md](SKILL.md) を参照してください。

### 動作確認状況と免責事項

- **一括アップグレードと OS 間の移行**：作者が両方の手順を実際に試し、検証したプロジェクトで問題なく使えることを確認しています。その他のプラグインのバージョンやプロジェクトの組み合わせについては、検証が完了していません。
- **自動バックアップ**：アップグレード前に元の `.als` と同じフォルダーへ `.als.bak_upg` を、OS 間の変換前には `.als.bak_os` を作成します。同名のバックアップがある場合はそのまま保持します。アップグレード時に `--backup-dir` を指定すると、変更前の `.als` が指定先にもコピーされます。プロジェクトフォルダー全体や外部素材は別途バックアップしてください。
- **Serum 1 → Serum 2 のプリセット移行**：Ableton Live の Serum 1（VST2）からプリセットを `.fxp` として書き出し、Serum 2 で読み込めます。書き出しでは読み取った元のプリセットデータを保持します。過去の検証では 152 個のプリセットを独立した VST3 ホストで読み込み、レンダリングしました。その検証では各プロジェクトを Live で再生していません。読み込み後はパラメーターと再生結果を確認し、カスタムウェーブテーブルなどの外部素材が利用できることも確認してください。
- **Studio One／Studio Pro**：プラグインの移動と再スキャン、対応する `.song` プロジェクトの移行確認を支援します。プラグインの状態、デバイス識別子、オートメーション、素材を確認します。付属の変換スクリプトは Ableton Live の `.als` 用で、`.song` の変換にはプロジェクトとプラグインごとの対応が必要です。重複プラグインを削除する前に、各 DAW のスキャン先とプロジェクトでの使用状況を確認してください。
- **Max for Live**：プラグインのラッピングは十分に検証されていません。画面表示、パラメーターの割り当て、オートメーションの動作はプラグインによって異なる場合があります。まずセットのコピーでお試しください。

本ツールは現状のまま提供されます。一部の機能で互換性の問題が発生する可能性があるため、変更内容と再生結果はご自身でご確認ください。

互換性については [Xfer Records の Serum 2 アップグレード FAQ](https://support.xferrecords.com/article/58-how-to-upgrade-from-serum-1-to-serum-2) をご覧ください。

---

Ableton Live and Max for Live are trademarks of Ableton AG.
