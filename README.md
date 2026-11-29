# ComfyUI Audio Waveform DAW View

A lightweight custom node for ComfyUI that visualizes audio waveforms in a DAW-style layout (with timeline ruler, amplitude markers, and stereo L/R channels). Supports both raw `AUDIO` tensors and exported video files (`VHS_FILENAMES` from VideoHelperSuite) to verify exact audio duration and silent padding after encoding.

ComfyUI上で音声波形をDAW風（タイムラインルーラー・音量目盛り・ステレオL/R分離表示）で画像出力する軽量カスタムノードです。エンコード前の `AUDIO` 入力だけでなく、VideoHelperSuite (`Video Combine`) から出力された実動画ファイル (`VHS_FILENAMES`) からの音声抽出にも対応しており、PCM / AAC 変換後の実尺や末尾の無音パディングをキャンバス上で直接確認できます。

<img width="2908" height="724" alt="スクリーンショット 2026-11-29 12 03 51" src="https://github.com/user-attachments/assets/e6f7b5f7-3e22-4786-a29a-4621c63a9e84" />

<img width="2868" height="892" alt="スクリーンショット 2026-11-29 12 00 54" src="https://github.com/user-attachments/assets/ccd68258-6a11-42df-8efa-76da12796cbc" />


---

## Features / 主な機能

* **DAW-Style Visualization / DAW風波形表示:** Displays a time ruler (in seconds), amplitude grid (`1.0` to `-1.0`), and separate Left/Right stereo channels as a ComfyUI `IMAGE` output.
* **Direct `VHS_FILENAMES` Support / 動画ファイル直結検証:** Extracts the actual audio track via FFmpeg directly from `Video Combine` (`Filenames` output) to inspect post-encode timing and padding.
* **Zero Heavy Dependencies / 軽量設計:** Built with standard ComfyUI dependencies (`torch`, `numpy`, `Pillow`, and `imageio-ffmpeg` / system `ffmpeg`).

---

## Installation / インストール方法

### Option 1: ComfyUI Manager
1. Open **ComfyUI Manager** → **Install via Git URL**.
2. Paste the repository URL:
   ```text
   https://github.com/trancesupura/comfyui-audio-daw-view
   ```
3. Restart ComfyUI.

### Option 2: Manual / 手動導入
Navigate to your `ComfyUI/custom_nodes` directory and run:
```bash
git clone https://github.com/trancesupura/comfyui-audio-daw-view.git
```
Restart ComfyUI.

---

## Usage / 使い方

1. Double-click the canvas and search for **`Audio Waveform DAW View`** (Category: `audio/visualization`).
2. Connect **either** of the following inputs:
   * **`audio` (`AUDIO`):** Connect any standard audio output to preview raw waveform and duration.
   * **`filenames` (`VHS_FILENAMES`):** Connect the `Filenames` output from `Video Combine` (VHS) to inspect the actual encoded audio inside the output video file. *(Note: If both are connected, `filenames` takes priority.)*
3. Connect the **`IMAGE`** output to a **`Preview Image`** node.

---

## License / ライセンス

MIT License
