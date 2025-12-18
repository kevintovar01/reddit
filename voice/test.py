from bark import SAMPLE_RATE, generate_audio, preload_models
from scipy.io.wavfile import write as write_wav
from IPython.display import Audio
import torch

# 1. Guardamos la referencia a torch.load original
old_torch_load = torch.load

# 2. Creamos una nueva función que fuerza weights_only=False
def new_torch_load(*args, **kwargs):
    kwargs["weights_only"] = False  # forzamos a False
    return old_torch_load(*args, **kwargs)

# 3. Reemplazamos torch.load solo temporalmente
try:
    torch.load = new_torch_load  # Activamos el monkey-patch

    # 4. Cargamos los modelos con Bark
    preload_models(
        text_use_small=True,
        coarse_use_small=True,
        fine_use_small=True,
        codec_use_gpu=False
    )

finally:
    torch.load = old_torch_load  # Restauramos torch.load al finalizar

# 5. Generamos el audio
text_prompt = """
    Hello, my name is Suno. And, uh — and I like pizza. [laughs] 
    But I also have other interests such as playing tic tac toe.
"""
audio_array = generate_audio(text_prompt)

# 6. Guardamos el audio en un archivo
write_wav("bark_generation.wav", SAMPLE_RATE, audio_array)

# 7. Reproducimos el audio en el notebook
Audio(audio_array, rate=SAMPLE_RATE)
