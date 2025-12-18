from moviepy import VideoFileClip, TextClip, CompositeVideoClip, AudioFileClip

clip = (
    VideoFileClip("/home/kevin/Documents/clipsCreated/fondo10.mp4.webm")
    .subclipped(0, 153)
    .with_volume_scaled(0.8)
)

audio = AudioFileClip("/home/kevin/Documents/clipsCreated/musica/Delight.mp3").subclipped(0, 153)
clip.audio = audio
# Overlay the text clip on the first video clip
final_video = CompositeVideoClip([clip])
final_video.write_videofile("result.mp4", fps=30)


ydl_opts = {
    'progress_hooks': [lambda d: print(d['status'])],
}