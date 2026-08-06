class CosyVoiceAdapter:

    def __init__(self):
        self.model = None

    def load(self):
        print("Loading CosyVoice...")

    def generate(self, text: str):
        return {
            "status": "success",
            "engine": "CosyVoice",
            "text": text
        }