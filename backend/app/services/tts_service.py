from pathlib import Path

from app.engines.engine_manager import EngineManager


class TTSService:

    def __init__(self):
        self.engine_manager = EngineManager()

    def generate(
        self,
        text: str,
        engine: str = "chatterbox",
    ):

        output_dir = Path("output")
        output_dir.mkdir(exist_ok=True)

        output_file = output_dir / "story.wav"

        tts_engine = self.engine_manager.get_engine(engine)

        return tts_engine.generate(
            text=text,
            output_file=str(output_file),
        )

    def available_engines(self):
        return self.engine_manager.list_engines()