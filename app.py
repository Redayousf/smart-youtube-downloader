from yt_dlp import YoutubeDL

print("== Smart YouTube Dowloader ==")
url = input("Please enter the YouTube URL: ")
print("You entered this URL:", url)

print("\n[1] Video and Audio (MP4)")
print("[2] Audio only (MP3)")

choice = input("Choose download type (1 or 2): ")
print("You selected option:", choice)
ydl_opts = {}
if choice == "1":
    print("Preparing Video...")
    ydl_opts = {'format': 'bestvideo[height<=1080]+bestaudio/best', 'merge_output_format': 'mp4'}
elif choice == "2":
    print("Preparing Audio...")
    ydl_opts = {'format': 'bestvideo/best', 'postprocessors': [{'key': 'FFmpegExtractAudio', 'preferredcodec': 'mp3', 'preferredquality': '192'}]}
else:
    print("Invalid choice!") 

with YoutubeDL() as ydl:
    ydl.download([url])
