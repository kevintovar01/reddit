from moviepy import *
from moviepy.video.fx import Crop

clips = []
path0 = "vvideo0.mp4.webm"


clip0 = VideoFileClip(path0).subclipped(0, 10)
clips.append(clip0)


path1 = "vvideo1.mp4.webm"
clip1 = VideoFileClip(path1).subclipped(30, 40)

#risize clip1 to same width

print('clip1 before resize: ', clip1.size)
clip1 = clip1.resized(width=clip0.size[0])


print('clip1 after resize: ', clip1.size)
clips.append(clip1)

compositeclip = concatenate_videoclips(clips, method="compose")

#read some audio here

audio = AudioFileClip("audio.mp3").subclipped(20, 40)
compositeclip.audio = audio

(w, h) = compositeclip.size
target_height = int(w * (16 / 9))
target_width = w

if target_height > h:
    target_height = h
    target_width = int(h * (9 / 16))

x1 = (w - target_width) // 2
y1 = (h - target_height) // 2
x2 = x1 + target_width
y2 = y1 + target_height

compositeclip = compositeclip.cropped(
    x1=x1,
    y1=y1,
    x2=x2   ,
    y2=y2,
)
# compositeclip = compositeclip.cropped(
#     width=600,  # Ancho deseado
#     height=5000,  # Altura deseada
#     x_center=w // 2,  # Centrar en el ancho del video original
#     y_center=h // 2,  # Centrar en la altura del video original
# )

print(compositeclip.size)

compositeclip.write_videofile("testing1.mp4", fps=30)

