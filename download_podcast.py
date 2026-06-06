#!/usr/bin/env python3
"""
小宇宙转md — 小宇宙播客字幕/元数据下载工具

只下载字幕文本和元数据，不下载音频文件。
输出格式为 txt（纯文本字幕）和 md（元数据）。

用法:
    python download_podcast.py <小宇宙链接> [选项]

示例:
    python download_podcast.py https://www.xiaoyuzhoufm.com/podcast/625635587bfca4e73e990703
    python download_podcast.py https://www.xiaoyuzhoufm.com/podcast/625635587bfca4e73e990703 --max 5
    python download_podcast.py https://www.xiaoyuzhoufm.com/podcast/625635587bfca4e73e990703 --format srt
    python download_podcast.py https://www.xiaoyuzhoufm.com/podcast/625635587bfca4e73e990703 --output ./my_podcasts

依赖:
    xyz-dl (pip install xyz-dl)
"""

import argparse
import os
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(
        description="下载小宇宙播客字幕和元数据（默认不下载音频）"
    )
    parser.add_argument("url", help="小宇宙播客链接")
    parser.add_argument(
        "--max", "-m",
        type=int,
        default=0,
        help="下载集数上限（默认全部）"
    )
    parser.add_argument(
        "--format", "-f",
        choices=["txt", "srt", "both"],
        default="txt",
        help="字幕格式（默认 txt）"
    )
    parser.add_argument(
        "--output", "-o",
        default=None,
        help="输出目录（默认 ./podcast_downloads）"
    )

    args = parser.parse_args()

    # 确定输出目录
    output_dir = args.output or os.path.join(os.getcwd(), "podcast_downloads")
    os.makedirs(output_dir, exist_ok=True)

    # 构建命令 — 默认不下载音频
    cmd = ["xyz-dl", args.url, "-o", output_dir, "--save-only"]

    if args.max > 0:
        cmd.extend(["--max-episodes", str(args.max)])

    if args.format == "txt":
        cmd.extend(["--subtitles", "txt"])
    elif args.format == "srt":
        cmd.extend(["--subtitles", "srt"])
    elif args.format == "both":
        cmd.extend(["--subtitles", "txt", "--subtitles", "srt"])

    print(f"🎧 开始下载播客...")
    print(f"   URL: {args.url}")
    print(f"   输出: {output_dir}")
    print(f"   模式: 仅字幕+元数据（不下载音频）")
    print(f"   字幕: {args.format}")
    if args.max > 0:
        print(f"   集数: 最近 {args.max} 集")
    else:
        print(f"   集数: 全部")
    print()

    # 执行
    result = subprocess.run(cmd, capture_output=False, text=True)

    if result.returncode != 0:
        print(f"\n❌ 下载失败 (exit code {result.returncode})")
        sys.exit(1)

    print(f"\n✅ 下载完成！文件保存在: {output_dir}")


if __name__ == "__main__":
    main()
