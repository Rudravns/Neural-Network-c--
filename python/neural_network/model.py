from __future__ import annotations

from dataclasses import fields
from typing import Sequence

import numpy as np

from .config import NNConfig
from .exceptions import NativeModuleError, ShapeError

try:
    from . import _native
except ImportError as error:
    _native = None
    _native_import_error = error
else:
    _native_import_error = None

class Model:
    """Python wrapper around the compiled C++ forward-pass implementation."""

    def __init__(self, config: NNConfig | None = None):
        if _native is None:
            raise NativeModuleError(
                "The C++ extension could not be loaded. Build the _native CMake "
                "target or run build_python.ps1, and check its runtime dependencies."
            ) from _native_import_error

        self.config = config if config is not None else NNConfig()
        if not isinstance(self.config, NNConfig):
            raise TypeError("config must be an NNConfig instance.")
        self.config.validate()

        native_config = _native.NNConfig()
        for field in fields(self.config):
            setattr(native_config, field.name, getattr(self.config, field.name))
        self._model = _native.Model(native_config)

    def forward(self, inputs: Sequence[Sequence[float]] | Sequence[float]) -> list[list[float]]:
        values = np.asarray(inputs, dtype=np.float64)
        if values.ndim == 1:
            values = values.reshape(1, -1)
        if values.ndim != 2 or values.shape[0] == 0:
            raise ShapeError("inputs must be a non-empty one- or two-dimensional array.")
        if values.shape[1] != self.config.input_size:
            raise ShapeError(
                f"input width must be {self.config.input_size}, got {values.shape[1]}."
            )
        return self._model.forward(values.tolist())
