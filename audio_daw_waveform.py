import os
import shutil
import subprocess
import torch
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import folder_paths


class AudioDawWaveform:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "width": ("INT", {"default": 1400, "min": 600, "max": 4096, "step": 50}),
                "height": ("INT", {"default": 450, "min": 250, "max": 1200, "step": 25}),
                "show_grid": ("BOOLEAN", {"default": True}),
            },
            "optional": {
                "audio": ("AUDIO",),
                "filenames": ("VHS_FILENAMES",),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "generate_waveform"
    CATEGORY = "audio/visualization"

    def _get_allowed_dirs(self):
        dirs = []
        for fn in (
            getattr(folder_paths, "get_output_directory", None),
            getattr(folder_paths, "get_input_directory", None),
            getattr(folder_paths, "get_temp_directory", None),
        ):
            if callable(fn):
                try:
                    p = fn()
                    if p:
                        dirs.append(os.path.realpath(p))
                except Exception:
                    pass
        return dirs

    def _validate_video_path(self, video_path):
        if not video_path or not isinstance(video_path, str):
            raise ValueError("Invalid video path.")
        real_path = os.path.realpath(video_path)
        allowed_dirs = self._get_allowed_dirs()
        is_allowed = False
        for base_dir in allowed_dirs:
            try:
                if os.path.commonpath([real_path, base_dir]) == base_dir:
                    is_allowed = True
                    break
            except ValueError:
                continue
        if not is_allowed:
            raise ValueError(
                f"Access denied: video file must be inside ComfyUI's input, output, or temp directory ({real_path})"
            )
        if not os.path.isfile(real_path):
            raise FileNotFoundError(f"動画ファイルが見つかりません: {real_path}")
        return real_path

    def _get_ffmpeg_path(self):
        # 1. 環境変数やVHSのパス、システムのPATHから検索
        for key in ["VHS_FORCE_FFMPEG_PATH", "FFMPEG_PATH"]:
            val = os.environ.get(key)
            if val and os.path.isfile(val):
                return val
        sys_ffmpeg = shutil.which("ffmpeg")
        if sys_ffmpeg:
            return sys_ffmpeg
        # 2. ComfyUIの仮想環境内にある imageio_ffmpeg から取得（最も確実）
        try:
            import imageio_ffmpeg
            return imageio_ffmpeg.get_ffmpeg_exe()
        except Exception:
            pass
        return "ffmpeg"

    def _load_audio_from_video(self, video_path):
        safe_path = self._validate_video_path(video_path)
        ffmpeg_exe = self._get_ffmpeg_path()
        cmd = [
            ffmpeg_exe, "-v", "error", "-i", safe_path,
            "-f", "f32le", "-acodec", "pcm_f32le", "-ac", "2", "-ar", "48000", "-"
        ]
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if proc.returncode != 0 or len(proc.stdout) == 0:
            raise RuntimeError(f"FFmpeg audio extraction failed: {proc.stderr.decode(errors='ignore')}")
        raw = np.frombuffer(proc.stdout, dtype=np.float32)
        samples = raw.reshape(-1, 2).T
        return samples, 48000

    def generate_waveform(self, width, height, show_grid, audio=None, filenames=None):
        title_suffix = ""
        if filenames is not None and len(filenames) >= 2 and len(filenames[1]) > 0:
            video_path = filenames[1][-1]
            samples, sample_rate = self._load_audio_from_video(video_path)
            title_suffix = f" [{os.path.basename(video_path)}]"
        elif audio is not None:
            waveform_tensor = audio["waveform"]
            sample_rate = audio["sample_rate"]
            samples = waveform_tensor[0].cpu().numpy()
        else:
            raise ValueError("audio または filenames のどちらかを接続してください。")

        channels = samples.shape[0]
        num_samples = samples.shape[1]
        duration = num_samples / sample_rate

        bg_color = (19, 21, 29)
        img = Image.new("RGB", (width, height), bg_color)
        draw = ImageDraw.Draw(img)

        try:
            font = ImageFont.truetype("arial.ttf", 11)
            font_title = ImageFont.truetype("arial.ttf", 12)
        except Exception:
            font = ImageFont.load_default()
            font_title = font

        left_margin = 65
        right_margin = 35
        top_ruler_height = 32
        bottom_margin = 12
        plot_w = width - left_margin - right_margin
        plot_h_total = height - top_ruler_height - bottom_margin

        # 1. タイムラインルーラー
        draw.rectangle([0, 0, width, top_ruler_height], fill=(22, 24, 33))
        draw.line([0, top_ruler_height, width, top_ruler_height], fill=(48, 52, 68), width=1)

        interval = 1.0 if duration > 5 else 0.5
        if duration > 20:
            interval = 2.0

        num_ticks = int(duration / interval) + 1
        for i in range(num_ticks):
            sec = i * interval
            if sec > duration:
                break
            x = left_margin + int((sec / duration) * plot_w)
            draw.line([x, top_ruler_height - 6, x, top_ruler_height], fill=(160, 165, 185), width=1)
            draw.text((x - 6, top_ruler_height - 23), f"{sec:.1f}s" if sec % 1 != 0 else f"{int(sec)}", fill=(180, 185, 200), font=font)

            for sub in range(1, 5 if interval == 0.5 else 10):
                sub_sec = sec + sub * (0.1 if interval == 0.5 else 0.1 * interval)
                if sub_sec < duration:
                    sx = left_margin + int((sub_sec / duration) * plot_w)
                    draw.line([sx, top_ruler_height - 3, sx, top_ruler_height], fill=(70, 75, 90), width=1)

        end_x = left_margin + plot_w
        draw.line([end_x, 0, end_x, top_ruler_height], fill=(220, 120, 120), width=1)
        draw.text((end_x - 38, top_ruler_height - 23), f"{duration:.3f}s", fill=(230, 150, 150), font=font)

        # 2. チャンネル描画
        num_tracks = 2 if channels >= 2 else 1
        track_h = int(plot_h_total / num_tracks)

        wave_color = (110, 104, 229)
        wave_border = (140, 133, 255)
        grid_color = (36, 39, 53)
        center_line_color = (55, 60, 78)

        for ch_idx in range(num_tracks):
            ch_data = samples[ch_idx] if ch_idx < channels else samples[0]
            track_top = top_ruler_height + ch_idx * track_h
            track_bottom = track_top + track_h - 6
            track_center = (track_top + track_bottom) / 2
            track_amp_h = (track_bottom - track_top) / 2

            draw.rectangle([left_margin, track_top, width - right_margin, track_bottom], fill=(16, 18, 24))
            draw.line([left_margin, track_center, width - right_margin, track_center], fill=center_line_color, width=1)

            levels = [("1.0", 1.0), ("0.5", 0.5), ("0.0", 0.0), ("-0.5", -0.5), ("-1.0", -1.0)]
            for label, val in levels:
                ly = track_center - val * track_amp_h
                draw.text((left_margin - 34, ly - 6), label, fill=(130, 135, 150), font=font)
                if show_grid and val != 0.0:
                    draw.line([left_margin, ly, width - right_margin, ly], fill=grid_color, width=1)

            ch_name = f"Ch 1 - Left{title_suffix}" if ch_idx == 0 else "Ch 2 - Right"
            draw.text((left_margin + 12, track_top + 6), ch_name, fill=(180, 190, 220), font=font_title)

            points_upper = []
            points_lower = []

            for x_pixel in range(plot_w):
                start_sample = int(x_pixel * (num_samples / plot_w))
                end_sample = min(num_samples, int((x_pixel + 1) * (num_samples / plot_w)))
                if start_sample >= end_sample:
                    continue

                chunk = ch_data[start_sample:end_sample]
                max_val = np.max(chunk)
                min_val = np.min(chunk)

                y_max = track_center - max_val * track_amp_h
                y_min = track_center - min_val * track_amp_h

                points_upper.append((left_margin + x_pixel, y_max))
                points_lower.insert(0, (left_margin + x_pixel, y_min))

            polygon_pts = points_upper + points_lower
            if len(polygon_pts) >= 4:
                draw.polygon(polygon_pts, fill=wave_color, outline=wave_border)

            draw.rectangle([left_margin, track_top, width - right_margin, track_bottom], outline=(50, 55, 70), width=1)

        img_np = np.array(img).astype(np.float32) / 255.0
        img_tensor = torch.from_numpy(img_np).unsqueeze(0)
        return (img_tensor,)
