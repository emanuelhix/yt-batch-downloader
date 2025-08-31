import yt_dlp

user_input = input("Do you want to strip URLs to only the main video? (yes/no): ").strip().lower()
STRIP_URL = user_input in ['yes', 'y']

MUSIC_PATH = 'F:/Music' # where the music will be downloaded to. its best if this is the mp3 devices music directory 

def strip_url(url: str) -> str:
    # youtube gives out a bunch of extra stuff, like the list of videos in the playlist, etc. this strips it down to just the main video url
    return url.split('&')[0] 

urls = [
    "https://www.youtube.com/watch?v=S4ASwGMxSWg&list=PL-9AI1-of8csAz1hlU5ZquzYFJjMu0HDU",
    "https://www.youtube.com/watch?v=6mtn1YWyJas&list=PL-9AI1-of8ctXoJ6PkCenn7YZCla7N-yY",
    "https://www.youtube.com/watch?v=-1nicCsZzBE&list=PL-9AI1-of8csUgQBuy0GvDQuIJUC_jdVz",
    "https://www.youtube.com/watch?v=orpQjsJgJpc&list=PL-9AI1-of8cv1k1oZqGPmh-sD3r_I5Gjn"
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



