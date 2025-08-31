import yt_dlp

user_input = input("Do you want to strip URLs to only the main video? (yes/no): ").strip().lower()
STRIP_URL = user_input in ['yes', 'y']

user_music_path = input("Enter the path where music should be downloaded (leave blank for default 'F:/Music'): ").strip()
MUSIC_PATH = user_music_path if user_music_path else 'F:/Music'  # where the music will be downloaded to. it's best if this is the mp3 device's music directory

def strip_url(url: str) -> str:
    # youtube gives out a bunch of extra stuff, like the list of videos in the playlist, etc. this strips it down to just the main video url
    return url.split('&')[0] 

urls = [
"https://www.youtube.com/watch?v=-XWmBeVRWoc&list=PLEIj3poa82rchyFPYHqOK2lfJILXRlT7V"
]

for i in range(len(urls)):
    url = urls[i]
    if STRIP_URL:
        url = strip_url(urls[i])
    print(url)
    urls[i] = url

ydl_opts = {
    'format': 'bestaudio/best',
    'postprocessors': [{  # Extract audio using ffmpeg
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
    }],
    'outtmpl': f'{MUSIC_PATH}/%(title)s.%(ext)s',
    'ignoreerrors': True,  # Continue downloading even if some videos fail
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    error_code = ydl.download(urls)
    if error_code == 0:
        print("Download completed successfully!")
    else:
        print("Download failed!")



