from chatterbox.tts import ChatterboxTTS
import torch
import torchaudio
from pathlib import Path


class ChatterboxAdapter:

    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = None

    def load(self):
        if self.model is None:
            print(f"Loading Chatterbox on {self.device}...")
            self.model = ChatterboxTTS.from_pretrained(device=self.device)

    def generate(self, text: str, output_file: str):
        wav = self.model.generate(text=text)

        # Normalize tensor shape
        if wav.ndim == 1:
            wav = wav.unsqueeze(0)
        elif wav.ndim == 3:
            wav = wav.squeeze(0)

        torchaudio.save(
            output_file,
            wav.cpu(),
            self.model.sr,
        )

        return output_file