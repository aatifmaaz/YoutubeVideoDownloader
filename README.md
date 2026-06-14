# YouTube Downloader (tkinter + yt-dlp)

Simple GUI app to download YouTube videos at selected resolutions using `yt-dlp` and `tkinter`.

## Requirements

- Python 3.8+ (3.12 tested)
- `yt-dlp` package
- `tkinter` (usually included with standard Python on Windows)

## Installation

1. Install `yt-dlp`:

```powershell
python -m pip install -U yt-dlp
```

2. Save `youtube.py` somewhere convenient (this repo contains `youtube.py`).

## Usage

Run the GUI:

```powershell
python youtube.py
```

Workflow:
- Enter a YouTube URL.
- Click **Fetch Available Qualities** to populate the quality dropdown.
- Choose a download folder with **Browse**.
- Select the desired video quality and click **Download**.

Downloaded files will be saved as `%(title)s.%(ext)s` in the chosen folder and merged to MP4 when needed.

## Notes

- The app uses `yt-dlp` to query formats and download; network access is required.
- If `tkinter` is missing, install a Python distribution that includes it or enable it for your platform.
- The script merges best audio/video when necessary and outputs MP4 files.

## How to push to GitHub

Initialize a repo (if needed) and push:

```powershell
git init
git add youtube.py README.md
git commit -m "Add YouTube downloader GUI"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

Replace the remote URL with your repository.

## License

Add a license if you plan to share this publicly.
