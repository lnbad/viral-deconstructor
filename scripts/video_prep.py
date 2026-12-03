#!/usr/bin/env python3
"""
视频预处理：抽关键帧 + 抽音轨 + 读元数据，输出 manifest.json

用于 viral-deconstructor 技能的视频管线。运行一次即可得到：
  - 关键帧图片（按场景切变抽取，附精确时间戳）
  - 音轨文件（供语音转写）
  - 元数据（时长、分辨率、fps、帧数、是否含音轨）

用法：
  python video_prep.py <视频路径> [--out 输出目录] [--max-frames N] [--threshold 阈值] [--scale 宽度]
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path


def find_tool(name):
    """在 PATH 中查找可执行文件，找不到返回 None。"""
    return shutil.which(name)


def run(cmd, loglevel="error"):
    """运行子进程，返回 CompletedProcess；失败时抛 RuntimeError。"""
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError((result.stderr or "").strip() or f"命令失败: {' '.join(cmd)}")
    return result


def get_metadata(ffprobe, video_path):
    """用 ffprobe 读取时长、分辨率、fps、帧数、音轨信息。"""
    cmd = [
        ffprobe, "-v", "error", "-print_format", "json",
        "-show_format", "-show_streams", str(video_path),
    ]
    result = run(cmd)
    info = json.loads(result.stdout)

    meta = {"duration": None, "width": None, "height": None,
            "fps": None, "frame_count": None, "has_audio": False}

    for stream in info.get("streams", []):
        if stream.get("codec_type") == "video":
            meta["width"] = stream.get("width")
            meta["height"] = stream.get("height")
            meta["frame_count"] = stream.get("nb_frames")
            fps = stream.get("avg_frame_rate")
            if fps and "/" in fps:
                num, den = fps.split("/", 1)
                try:
                    meta["fps"] = round(int(num) / int(den), 3)
                except (ValueError, ZeroDivisionError):
                    meta["fps"] = fps
            else:
                meta["fps"] = fps
        elif stream.get("codec_type") == "audio":
            meta["has_audio"] = True

    fmt = info.get("format", {})
    if meta["duration"] is None:
        meta["duration"] = fmt.get("duration")
    meta["format_name"] = fmt.get("format_name")
    return meta


def extract_frames(ffmpeg, video_path, out_dir, max_frames, threshold, scale):
    """按场景切变抽关键帧，返回 [(路径, 时间戳秒), ...] 列表。"""
    frames_dir = out_dir / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)

    vf = f"scale={scale}:-2,select='gt(scene,{threshold})',showinfo"
    cmd = [
        ffmpeg, "-v", "info", "-i", str(video_path),
        "-vf", vf, "-vsync", "vfr",
        "-frames:v", str(max_frames),
        str(frames_dir / "frame_%04d.jpg"),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    times = [float(t) for t in re.findall(r"pts_time:([\d.]+)", result.stderr)]
    frames = sorted(frames_dir.glob("frame_*.jpg"))

    if not frames:
        # 场景切变太少时兜底：按 1fps 均匀抽帧
        cmd = [
            ffmpeg, "-v", "error", "-i", str(video_path),
            "-vf", f"fps=1,scale={scale}:-2",
            "-frames:v", str(max_frames),
            str(frames_dir / "frame_%04d.jpg"),
        ]
        run(cmd)
        frames = sorted(frames_dir.glob("frame_*.jpg"))
        times = []

    result_frames = []
    for i, f in enumerate(frames):
        ts = times[i] if i < len(times) else None
        result_frames.append({"path": str(f), "ts": ts})
    return result_frames


def extract_audio(ffmpeg, video_path, out_dir):
    """提取音轨，返回音频路径；无音轨或失败返回 None。"""
    candidates = [
        ("audio.mp3", ["-acodec", "libmp3lame", "-q:a", "4"]),
        ("audio.m4a", ["-acodec", "aac", "-b:a", "128k"]),
    ]
    for name, codec in candidates:
        audio_path = out_dir / name
        cmd = [ffmpeg, "-v", "error", "-i", str(video_path), "-vn"] + codec + [str(audio_path)]
        try:
            run(cmd)
        except RuntimeError:
            continue
        if audio_path.exists() and audio_path.stat().st_size > 0:
            return str(audio_path)
    return None


def main():
    parser = argparse.ArgumentParser(description="视频预处理：抽帧 + 抽音轨 + 读元数据")
    parser.add_argument("video", help="输入视频路径")
    parser.add_argument("--out", help="输出目录（默认视频同目录下 .viral_deconstruct）")
    parser.add_argument("--max-frames", type=int, default=12, help="最多抽多少关键帧（默认 12）")
    parser.add_argument("--threshold", type=float, default=0.3, help="场景切变阈值（默认 0.3）")
    parser.add_argument("--scale", type=int, default=640, help="抽帧缩放宽度（默认 640）")
    args = parser.parse_args()

    video_path = Path(args.video).resolve()
    if not video_path.exists():
        print(f"错误：视频不存在 {video_path}", file=sys.stderr)
        sys.exit(1)

    ffmpeg = find_tool("ffmpeg")
    ffprobe = find_tool("ffprobe")
    if not ffmpeg or not ffprobe:
        print("错误：未找到 ffmpeg/ffprobe。", file=sys.stderr)
        print("请先安装 ffmpeg 并加入 PATH：", file=sys.stderr)
        print("  Windows: winget install Gyan.FFmpeg 或 choco install ffmpeg", file=sys.stderr)
        print("  macOS:   brew install ffmpeg", file=sys.stderr)
        print("  Linux:   apt install ffmpeg / dnf install ffmpeg", file=sys.stderr)
        sys.exit(1)

    out_dir = Path(args.out).resolve() if args.out else video_path.parent / ".viral_deconstruct"
    out_dir.mkdir(parents=True, exist_ok=True)

    metadata = get_metadata(ffprobe, video_path)
    frames = extract_frames(ffmpeg, video_path, out_dir, args.max_frames, args.threshold, args.scale)
    audio = extract_audio(ffmpeg, video_path, out_dir)

    manifest = {
        "video": str(video_path),
        "metadata": metadata,
        "frames": frames,
        "audio": audio,
        "out_dir": str(out_dir),
    }
    manifest_path = out_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    print(json.dumps(manifest, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
