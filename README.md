# Video Downloader

A simple CLI tool to download videos from YouTube and other supported platforms using [yt-dlp](https://github.com/yt-dlp/yt-dlp).

## Requirements

- Python 3.8+
- ffmpeg (for merging video/audio streams and audio extraction)

## Installation

```bash
pip install -r requirements.txt
```

Install ffmpeg:
- **Ubuntu/Debian**: `sudo apt install ffmpeg`
- **macOS**: `brew install ffmpeg`
- **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html)

## Usage

```
python video_downloader.py [OPTIONS] URL
```

### Options

| Option | Description |
|---|---|
| `-o, --output DIR` | Output directory (default: current directory) |
| `-f, --format FORMAT` | Video format/quality (default: best available) |
| `--audio-only` | Download audio only as MP3 |
| `--list-formats` | List all available formats for the video |
| `--no-playlist` | Download only the video, not the whole playlist |
| `--subtitles` | Download English subtitles if available |
| `--filename TEMPLATE` | Custom filename template |

### Examples

Download a video in the best available quality:
```bash
python video_downloader.py https://www.youtube.com/watch?v=dQw4w9WgXcQ
```

Download to a specific directory:
```bash
python video_downloader.py -o ~/Downloads https://www.youtube.com/watch?v=dQw4w9WgXcQ
```

Download audio only (MP3):
```bash
python video_downloader.py --audio-only https://www.youtube.com/watch?v=dQw4w9WgXcQ
```

List available formats before downloading:
```bash
python video_downloader.py --list-formats https://www.youtube.com/watch?v=dQw4w9WgXcQ
```

Download a specific format (e.g., 720p):
```bash
python video_downloader.py --format "bestvideo[height<=720]+bestaudio/best[height<=720]" URL
```

Download with subtitles:
```bash
python video_downloader.py --subtitles https://www.youtube.com/watch?v=dQw4w9WgXcQ
```

Download a single video from a playlist URL (skip other playlist items):
```bash
python video_downloader.py --no-playlist https://www.youtube.com/watch?v=dQw4w9WgXcQ
```

## Filepath Tracking

After each download completes, the tool prints the absolute path(s) of the saved file(s):

```
Download complete.
Saved to: /home/user/Downloads/My Video Title.mp4
```

When downloading a playlist or when multiple files are produced (e.g. video + subtitles), all paths are listed:

```
Download complete.
Saved files:
  /home/user/Downloads/Video 1.mp4
  /home/user/Downloads/Video 2.mp4
```

## Supported Sites

yt-dlp supports 1000+ sites including YouTube, Vimeo, Twitter/X, Reddit, TikTok, and many more.
See the [full list](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md).
