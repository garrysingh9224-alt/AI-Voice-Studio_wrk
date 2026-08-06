from chatterbox.tts import ChatterboxTTS
import torchaudio
import torch

device = "cuda" if torch.cuda.is_available() else "cpu"

print(f"Using device: {device}")

print("Loading Chatterbox model...")
model = ChatterboxTTS.from_pretrained(device=device)

print("Generating speech...")

wav = model.generate(
    text="Hello Ravinder. Congratulations. Your AI Voice Studio is finally alive."
)

print("=" * 50)
print("TYPE :", type(wav))
print("SHAPE:", wav.shape)
print("DIM  :", wav.ndim)
print("=" * 50)

# Save according to tensor shape
if wav.ndim == 1:
    wav = wav.unsqueeze(0)
elif wav.ndim == 3:
    wav = wav.squeeze(0)

print("FINAL SHAPE:", wav.shape)

torchaudio.save(
    "output/chatterbox_test.wav",
    wav.cpu(),
    model.sr,
)

print("DONE!")