from pathlib import Path
from app.adapters.chatterbox import ChatterboxAdapter


class TTSService:

    def __init__(self):
        self.engine = ChatterboxAdapter()
        self.engine.load()

    def generate(self, text: str):
        output_dir = Path("output")
        output_dir.mkdir(exist_ok=True)

        output_file = output_dir / "story.wav"

        return self.engine.generate(
            text=text,
            output_file=str(output_file)
        )