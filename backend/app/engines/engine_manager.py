from app.engines.chatterbox_engine import ChatterboxEngine


class EngineManager:
    """
    Manages all available AI speech engines.
    """

    def __init__(self):
        self._engines = {
            "chatterbox": ChatterboxEngine(),
        }

        self._default_engine = "chatterbox"

    def get_engine(self, name: str | None = None):

        if name is None:
            name = self._default_engine

        engine = self._engines.get(name.lower())

        if engine is None:
            raise ValueError(f"Engine '{name}' not found.")

        engine.load()

        return engine

    def list_engines(self):
        return list(self._engines.keys())

    def set_default(self, name: str):

        if name not in self._engines:
            raise ValueError(f"Engine '{name}' not found.")

        self._default_engine = name