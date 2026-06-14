import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import yt_dlp

def fetch_formats():
    url = url_var.get()
    if not url:
        messagebox.showerror("Error", "Enter URL first")
        return

    try:
        with yt_dlp.YoutubeDL({'quiet': True}) as ydl:
            info = ydl.extract_info(url, download=False)

        formats = info.get("formats", [])
        video_set = set()

        for f in formats:
            if f.get("height"):
                video_set.add(str(f.get("height")))

        video_list = sorted(video_set, key=int)

        video_dropdown['values'] = video_list

        if video_list:
            video_quality_var.set(video_list[-1])  # highest available

        messagebox.showinfo("Done", "Video qualities loaded!")

    except Exception as e:
        messagebox.showerror("Error", str(e))


def download_video():
    url = url_var.get()
    path = path_var.get()
    vq = video_quality_var.get()

    if not url or not path or not vq:
        messagebox.showerror("Error", "Fill all fields")
        return

    try:
        format_string = (
            f"bestvideo[height={vq}]+bestaudio/"
            f"best[height={vq}]"
        )

        ydl_opts = {
            'format': format_string,
            'merge_output_format': 'mp4',
            'outtmpl': f"{path}/%(title)s.%(ext)s",
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        messagebox.showinfo("Success", "Downloaded!")

    except Exception as e:
        messagebox.showerror("Error", str(e))


def browse():
    folder = filedialog.askdirectory()
    if folder:
        path_var.set(folder)


# GUI setup
root = tk.Tk()
root.title("YouTube Downloader")
root.geometry("500x320")

url_var = tk.StringVar()
path_var = tk.StringVar()
video_quality_var = tk.StringVar()

# URL input
tk.Label(root, text="YouTube URL").pack()
tk.Entry(root, textvariable=url_var, width=60).pack(pady=5)

# Fetch formats
tk.Button(root, text="Fetch Available Qualities", command=fetch_formats).pack(pady=10)

# Video dropdown
tk.Label(root, text="Video Quality").pack()
video_dropdown = ttk.Combobox(root, textvariable=video_quality_var, state="readonly")
video_dropdown.pack()

# Folder selection
tk.Label(root, text="Download Folder").pack()
tk.Entry(root, textvariable=path_var, width=45).pack(side=tk.LEFT, padx=5)
tk.Button(root, text="Browse", command=browse).pack(side=tk.LEFT)

# Download button
tk.Button(root, text="Download", command=download_video,
          bg="green", fg="white").pack(pady=20)

root.mainloop()