from pathlib import Path

import torch
import torchaudio
from chatterbox.tts import ChatterboxTTS

from app.engines.base_engine import BaseEngine


class ChatterboxEngine(BaseEngine):

    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = None

    @property
    def name(self):
        return "Chatterbox"

    def load(self):
        if self.model is None:
            print(f"Loading {self.name} on {self.device}...")
            self.model = ChatterboxTTS.from_pretrained(device=self.device)

    def generate(self, text: str, output_file: str):

        if self.model is None:
            self.load()

        wav = self.model.generate(text=text)

        if wav.ndim == 1:
            wav = wav.unsqueeze(0)
        elif wav.ndim == 3:
            wav = wav.squeeze(0)

        Path(output_file).parent.mkdir(parents=True, exist_ok=True)

        torchaudio.save(
            output_file,
            wav.cpu(),
            self.model.sr,
        )

        return output_file