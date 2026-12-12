from dataclasses import dataclass
import math

from .exceptions import ConfigurationError


@dataclass
class NNConfig:
    input_size: int = 784
    hidden_size: int = 256
    num_hidden_layers: int = 2
    output_size: int = 10
    activation: str = "relu"
    use_bias: bool = True
    dropout: float = 0.2
    weight_decay: float = 1e-4
    use_batch_norm: bool = False
    batch_size: int = 64
    epochs: int = 50
    learning_rate: float = 0.001
    optimizer: str = "adam"
    loss_fn: str = "cross_entropy"
    lr_step_size: int = 15
    lr_gamma: float = 0.5
    early_stopping_patience: int = 5
    random_seed: int = 42
    log_interval: int = 5

    def __post_init__(self):
        self.validate()

    def validate(self) -> None:
        for name in ("input_size", "hidden_size", "num_hidden_layers", "output_size"):
            if getattr(self, name) <= 0:
                raise ConfigurationError(f"{name} must be positive.")

        for name in (
            "batch_size",
            "epochs",
            "lr_step_size",
            "early_stopping_patience",
            "log_interval",
        ):
            if getattr(self, name) <= 0:
                raise ConfigurationError(f"{name} must be positive.")

        if self.activation not in ("relu", "sigmoid"):
            raise ConfigurationError("activation must be 'relu' or 'sigmoid'.")
        if self.optimizer not in ("sgd", "adam", "adamw"):
            raise ConfigurationError("optimizer must be 'sgd', 'adam', or 'adamw'.")
        if self.loss_fn not in ("mse", "cross_entropy"):
            raise ConfigurationError("loss_fn must be 'mse' or 'cross_entropy'.")

        for name in ("learning_rate", "lr_gamma"):
            value = getattr(self, name)
            if not math.isfinite(value) or value <= 0:
                raise ConfigurationError(f"{name} must be a positive finite number.")
        if not math.isfinite(self.dropout) or not 0 <= self.dropout < 1:
            raise ConfigurationError("dropout must be in the range [0, 1).")
        if not math.isfinite(self.weight_decay) or self.weight_decay < 0:
            raise ConfigurationError("weight_decay must be a non-negative finite number.")
