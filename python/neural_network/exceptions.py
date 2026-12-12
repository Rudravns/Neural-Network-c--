class NeuralNetworkError(Exception):
    """Base exception for the Python neural-network package."""


class ConfigurationError(NeuralNetworkError, ValueError):
    """Raised when a model configuration is invalid."""


class ShapeError(NeuralNetworkError, ValueError):
    """Raised when input or parameter shapes are incompatible."""


class DatasetFormatError(NeuralNetworkError, ValueError):
    """Raised when an IDX dataset file is malformed."""


class NativeModuleError(NeuralNetworkError, ImportError):
    """Raised when the compiled C++ extension is unavailable."""
