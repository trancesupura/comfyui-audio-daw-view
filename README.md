# ComfyUI Audio Waveform DAW View

[English](#english) | [日本語](#%E6%97%A5%E6%9C%AC%E8%AA%9E)

---

<a id="english"></a>

## English

A lightweight custom node for ComfyUI that visualizes audio waveforms in a DAW-style layout (with timeline ruler, amplitude markers, and stereo L/R channels). Supports both raw `AUDIO` tensors and exported video files (`VHS_FILENAMES` from VideoHelperSuite) to verify exact audio duration and silent padding after encoding.

<img width="2908" height="724" alt="Audio input waveform preview" src="https://github.com/user-attachments/assets/e6f7b5f7-3e22-4786-a29a-4621c63a9e84" />

<img width="2868" height="892" alt="VHS_FILENAMES video audio extraction preview" src="https://github.com/user-attachments/assets/ccd68258-6a11-42df-8efa-76da12796cbc" />

### Features

* **DAW-Style Visualization**: Displays a time ruler (in seconds), amplitude grid (`1.0` to `-1.0`), and separate Left/Right stereo channels as a ComfyUI `IMAGE` output.
* **Direct `VHS_FILENAMES` Support**: Extracts the actual audio track via FFmpeg directly from `Video Combine` (`Filenames` output) to inspect post-encode timing and silent padding.
* **Zero Heavy Dependencies**: Built with standard ComfyUI dependencies (`torch`, `numpy`, `Pillow`, and `imageio-ffmpeg` / system `ffmpeg`).

### Installation

#### Option 1: ComfyUI Manager / Custom Nodes Manager (Recommended)

1. Open ComfyUI and navigate to **Manager** → **Custom Nodes Manager**.
2. Search for **`ComfyUI Audio DAW View`** (you can also search by publisher **`trance-supura`**).
3. Click **Install** on **ComfyUI Audio DAW View** (`trance-supura`) and wait for installation to complete.
4. **Restart ComfyUI** and reload your browser tab.

> **Tip:** If it does not appear in search results yet, refresh the node list in ComfyUI Manager and search again. You can also install it via **Install via Git URL** using: `https://github.com/trancesupura/comfyui-audio-daw-view`

#### Option 2: Git Clone (Manual)

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/trancesupura/comfyui-audio-daw-view.git
```

Restart ComfyUI after installation.

### Usage

1. Double-click the canvas and search for **`Audio Waveform DAW View`** (Category: `audio/visualization`).
2. Connect **either** of the following inputs:
   * **`audio` (`AUDIO`):** Connect any standard audio output to preview raw waveform and duration.
   * **`filenames` (`VHS_FILENAMES`):** Connect the `Filenames` output from `Video Combine` (VHS) to inspect the actual encoded audio inside the output video file. *(Note: If both are connected, `filenames` takes priority.)*
3. Connect the **`IMAGE`** output to a **`Preview Image`** node.

### License

MIT License

---

<a id="日本語"></a>

## 日本語

ComfyUI 上で音声波形を DAW 風（タイムラインルーラー・音量目盛り・ステレオ L/R 分離表示）で画像出力する軽量カスタムノードです。エンコード前の `AUDIO` 入力だけでなく、VideoHelperSuite（`Video Combine`）から出力された実動画ファイル（`VHS_FILENAMES`）からの音声抽出にも対応しており、PCM / AAC 変換後の実尺や末尾の無音パディングをキャンバス上で直接確認できます。

<img width="2908" height="724" alt="Audio input waveform preview" src="https://github.com/user-attachments/assets/e6f7b5f7-3e22-4786-a29a-4621c63a9e84" />

<img width="2868" height="892" alt="VHS_FILENAMES video audio extraction preview" src="https://github.com/user-attachments/assets/ccd68258-6a11-42df-8efa-76da12796cbc" />

### 主な機能

* **DAW 風波形表示**：タイムラインルーラー（秒単位）、音量グリッド（`1.0`〜`-1.0`）、およびステレオ Left / Right 分離チャンネルを ComfyUI の `IMAGE` 出力として描画します。
* **動画ファイル直結検証（`VHS_FILENAMES` 対応）**：`Video Combine`（`Filenames` 出力）から FFmpeg 経由で実音声トラックを直接抽出し、エンコード後の実尺や無音パディングを確認できます。
* **軽量設計**：ComfyUI の標準的な依存関係（`torch`、`numpy`、`Pillow`、および `imageio-ffmpeg` / システムの `ffmpeg`）のみで動作します。

### インストール方法

#### 方法 1：ComfyUI Manager（カスタムノードマネージャー）からインストール（推奨）

1. ComfyUI を開き、メニューから **Manager** → **Custom Nodes Manager** を開きます。
2. 検索欄に **`ComfyUI Audio DAW View`** と入力します（パブリッシャー名の **`trance-supura`** でも検索できます）。
3. 表示された **ComfyUI Audio DAW View**（作成者：`trance-supura`）の **Install** をクリックし、完了まで待ちます。
4. **ComfyUI を再起動**し、ブラウザのタブを再読み込みします。

> **補足：** 検索結果に出てこない場合は、ComfyUI Manager でノード一覧を更新してから再度検索してください。また、**Install via Git URL** から以下の URL を入力して導入することもできます： `https://github.com/trancesupura/comfyui-audio-daw-view`

#### 方法 2：手動インストール（Git Clone）

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/trancesupura/comfyui-audio-daw-view.git
```

配置後、ComfyUI を再起動してください。

### 使い方

1. キャンバスをダブルクリックし、**`Audio Waveform DAW View`**（カテゴリ：`audio/visualization`）を追加します。
2. 以下の入力の**いずれか**を接続します：
   * **`audio`（`AUDIO`）：** 標準の音声出力を接続して、エンコード前の波形と長さをプレビューします。
   * **`filenames`（`VHS_FILENAMES`）：** `Video Combine`（VHS）の `Filenames` 出力を接続して、出力動画ファイル内の実音声を検証します。（※両方が接続されている場合は `filenames` が優先されます。）
3. **`IMAGE`** 出力を **`Preview Image`** ノードに接続します。

### ライセンス

MIT License