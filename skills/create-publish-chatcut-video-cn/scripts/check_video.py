#!/usr/bin/env python3
"""Validate a rendered short-video file before platform upload."""

from __future__ import annotations

import argparse
import json
import plistlib
import shutil
import subprocess
import sys
from pathlib import Path


def fail_result(path: Path, issue: str, exit_code: int) -> int:
    print(
        json.dumps(
            {"ok": False, "path": str(path), "issues": [issue], "metadata": {}},
            ensure_ascii=False,
            indent=2,
        )
    )
    return exit_code


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--width", type=int, default=1080)
    parser.add_argument("--height", type=int, default=1920)
    parser.add_argument("--min-duration", type=float, default=60.0)
    parser.add_argument("--max-duration", type=float, default=120.0)
    parser.add_argument("--skip-dimensions", action="store_true")
    parser.add_argument("--skip-duration", action="store_true")
    args = parser.parse_args()

    path = args.video.expanduser().resolve()
    if not path.is_file():
        return fail_result(path, "video file does not exist", 1)
    ffprobe = shutil.which("ffprobe")
    mdls = shutil.which("mdls")
    probe_source = "ffprobe"
    if ffprobe:
        command = [
            ffprobe,
            "-v",
            "error",
            "-show_entries",
            "format=duration,format_name,size:stream=index,codec_type,codec_name,width,height,r_frame_rate,channels,sample_rate",
            "-of",
            "json",
            str(path),
        ]
        completed = subprocess.run(command, check=False, capture_output=True, text=True)
        if completed.returncode != 0:
            detail = completed.stderr.strip() or "ffprobe failed"
            return fail_result(path, detail, 2)
        probe = json.loads(completed.stdout)
    elif mdls:
        probe_source = "mdls"
        completed = subprocess.run(
            [mdls, "-plist", "-", str(path)],
            check=False,
            capture_output=True,
        )
        if completed.returncode != 0:
            detail = completed.stderr.decode(errors="replace").strip() or "mdls failed"
            return fail_result(path, detail, 2)
        item = plistlib.loads(completed.stdout)
        codecs = item.get("kMDItemCodecs") or []
        audio_present = bool(
            item.get("kMDItemAudioChannelCount") or item.get("kMDItemAudioBitRate")
        )
        probe = {
            "streams": [
                {
                    "index": 0,
                    "codec_type": "video",
                    "codec_name": codecs[0] if codecs else None,
                    "width": item.get("kMDItemPixelWidth"),
                    "height": item.get("kMDItemPixelHeight"),
                    "r_frame_rate": item.get("kMDItemVideoFrameRate"),
                }
            ],
            "format": {
                "duration": item.get("kMDItemDurationSeconds"),
                "format_name": path.suffix.lower().lstrip("."),
                "size": path.stat().st_size,
            },
        }
        if audio_present:
            probe["streams"].append(
                {
                    "index": 1,
                    "codec_type": "audio",
                    "codec_name": codecs[-1] if len(codecs) > 1 else "audio",
                    "channels": item.get("kMDItemAudioChannelCount"),
                }
            )
    else:
        return fail_result(path, "neither ffprobe nor macOS mdls is available", 2)
    streams = probe.get("streams", [])
    videos = [stream for stream in streams if stream.get("codec_type") == "video"]
    audios = [stream for stream in streams if stream.get("codec_type") == "audio"]
    fmt = probe.get("format", {})
    duration = float(fmt.get("duration") or 0.0)
    width = int(videos[0].get("width") or 0) if videos else 0
    height = int(videos[0].get("height") or 0) if videos else 0

    issues: list[str] = []
    if not videos:
        issues.append("no video stream")
    if not audios:
        issues.append("no audio stream")
    if not args.skip_dimensions and (width != args.width or height != args.height):
        issues.append(
            f"unexpected dimensions {width}x{height}; expected {args.width}x{args.height}"
        )
    if not args.skip_duration and not (args.min_duration <= duration <= args.max_duration):
        issues.append(
            f"duration {duration:.3f}s is outside {args.min_duration:.3f}-{args.max_duration:.3f}s"
        )
    if path.suffix.lower() != ".mp4":
        issues.append(f"unexpected extension {path.suffix or '<none>'}; expected .mp4")
    if path.stat().st_size <= 0:
        issues.append("file is empty")

    metadata = {
        "duration_seconds": round(duration, 3),
        "width": width,
        "height": height,
        "video_codec": videos[0].get("codec_name") if videos else None,
        "audio_codec": audios[0].get("codec_name") if audios else None,
        "audio_streams": len(audios),
        "frame_rate": videos[0].get("r_frame_rate") if videos else None,
        "format_name": fmt.get("format_name"),
        "size_bytes": path.stat().st_size,
        "probe_source": probe_source,
    }
    print(
        json.dumps(
            {"ok": not issues, "path": str(path), "issues": issues, "metadata": metadata},
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0 if not issues else 1


if __name__ == "__main__":
    sys.exit(main())
