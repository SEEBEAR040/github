#!/usr/bin/env python3
"""
Video Downloader CLI - Download videos from YouTube and other platforms using yt-dlp.
"""

import argparse
import sys
import os


def parse_args():
    parser = argparse.ArgumentParser(
        description="Download videos from YouTube and other supported platforms.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s https://www.youtube.com/watch?v=dQw4w9WgXcQ
  %(prog)s -o ~/Downloads https://www.youtube.com/watch?v=dQw4w9WgXcQ
  %(prog)s --audio-only https://www.youtube.com/watch?v=dQw4w9WgXcQ
  %(prog)s --format best https://www.youtube.com/watch?v=dQw4w9WgXcQ
  %(prog)s --list-formats https://www.youtube.com/watch?v=dQw4w9WgXcQ
        """,
    )
    parser.add_argument("url", help="URL of the video to download")
    parser.add_argument(
        "-o", "--output",
        default=".",
        help="Output directory (default: current directory)",
    )
    parser.add_argument(
        "-f", "--format",
        default="bestvideo+bestaudio/best",
        help="Video format/quality (default: best available)",
    )
    parser.add_argument(
        "--audio-only",
        action="store_true",
        help="Download audio only (MP3)",
    )
    parser.add_argument(
        "--list-formats",
        action="store_true",
        help="List available formats for the video",
    )
    parser.add_argument(
        "--no-playlist",
        action="store_true",
        help="Download only the video, not the whole playlist",
    )
    parser.add_argument(
        "--subtitles",
        action="store_true",
        help="Download subtitles if available",
    )
    parser.add_argument(
        "--filename",
        default="%(title)s.%(ext)s",
        help="Output filename template (default: video title)",
    )
    return parser.parse_args()


def build_ydl_opts(args):
    output_template = os.path.join(args.output, args.filename)

    opts = {
        "outtmpl": output_template,
        "noplaylist": args.no_playlist,
        "writesubtitles": args.subtitles,
        "subtitleslangs": ["en"] if args.subtitles else [],
    }

    if args.list_formats:
        opts["listformats"] = True
        return opts

    if args.audio_only:
        opts["format"] = "bestaudio/best"
        opts["postprocessors"] = [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ]
    else:
        opts["format"] = args.format
        opts["merge_output_format"] = "mp4"

    return opts


def make_filepath_tracker():
    """Return a (hook, filepaths) pair to track downloaded file paths."""
    filepaths = []

    def hook(d):
        if d["status"] == "finished":
            filepath = d.get("filename") or d.get("info_dict", {}).get("filepath")
            if filepath and filepath not in filepaths:
                filepaths.append(filepath)

    return hook, filepaths


def download(url, opts):
    try:
        import yt_dlp
    except ImportError:
        print("Error: yt-dlp is not installed. Run: pip install yt-dlp", file=sys.stderr)
        sys.exit(1)

    tracker_hook, filepaths = make_filepath_tracker()
    opts = dict(opts)
    opts.setdefault("progress_hooks", [])
    opts["progress_hooks"] = list(opts["progress_hooks"]) + [tracker_hook]

    with yt_dlp.YoutubeDL(opts) as ydl:
        ydl.download([url])

    return filepaths


def main():
    args = parse_args()

    os.makedirs(args.output, exist_ok=True)
    opts = build_ydl_opts(args)

    print(f"Downloading: {args.url}")
    if not args.list_formats:
        mode = "audio (MP3)" if args.audio_only else f"video ({args.format})"
        print(f"Mode: {mode}")
        print(f"Output: {args.output}")

    try:
        filepaths = download(args.url, opts)
        if not args.list_formats:
            print("Download complete.")
            if filepaths:
                if len(filepaths) == 1:
                    print(f"Saved to: {os.path.abspath(filepaths[0])}")
                else:
                    print("Saved files:")
                    for path in filepaths:
                        print(f"  {os.path.abspath(path)}")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
