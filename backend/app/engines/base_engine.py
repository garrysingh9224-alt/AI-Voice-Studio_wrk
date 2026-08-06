from abc import ABC, abstractmethod


class BaseEngine(ABC):
    """
    Base class for all Text-to-Speech engines.
    """

    @abstractmethod
    def load(self):
        """Load the AI model."""
        pass

    @abstractmethod
    def generate(self, text: str, output_file: str):
        """Generate speech from text."""
        pass

    @property
    @abstractmethod
    def name(self):
        """Engine name."""
        pass