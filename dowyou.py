import yt_dlp as youtube_dl

# download video
pathl = [
    'https://youtu.be/6stlCkUDG_s?si=i0KPPV_299jkN87X',
    
]
count = 0
for video_path in pathl:
    outname = 'fondo1'+str(count)
    ydl_opts = {'outtmpl': outname+".mp4",
                'cachedir': False}
    with youtube_dl.YoutubeDL(ydl_opts) as ydl:
        ydl.download([video_path])
    count += 1
