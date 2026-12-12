from pathlib import Path
import struct

import numpy as np

from .exceptions import DatasetFormatError


def load_mnist_images(file_path: str | Path) -> np.ndarray:
    """Load an IDX3 image file as a (count, rows, columns) uint8 array."""
    data = Path(file_path).read_bytes()
    if len(data) < 16:
        raise DatasetFormatError("MNIST image file is shorter than its IDX header.")

    magic, count, rows, columns = struct.unpack(">IIII", data[:16])
    if magic != 2051:
        raise DatasetFormatError(f"invalid MNIST image magic number: {magic}.")
    if count == 0 or rows == 0 or columns == 0:
        raise DatasetFormatError("MNIST image dimensions and count must be positive.")

    expected_size = count * rows * columns
    payload = data[16:]
    if len(payload) != expected_size:
        raise DatasetFormatError(
            f"MNIST image payload has {len(payload)} bytes; expected {expected_size}."
        )
    return np.frombuffer(payload, dtype=np.uint8).reshape(count, rows, columns).copy()


def load_mnist_labels(file_path: str | Path) -> np.ndarray:
    """Load an IDX1 label file as a one-dimensional uint8 array."""
    data = Path(file_path).read_bytes()
    if len(data) < 8:
        raise DatasetFormatError("MNIST label file is shorter than its IDX header.")

    magic, count = struct.unpack(">II", data[:8])
    if magic != 2049:
        raise DatasetFormatError(f"invalid MNIST label magic number: {magic}.")
    payload = data[8:]
    if count == 0 or len(payload) != count:
        raise DatasetFormatError(
            f"MNIST label payload has {len(payload)} bytes; expected {count}."
        )
    labels = np.frombuffer(payload, dtype=np.uint8).copy()
    if np.any(labels > 9):
        raise DatasetFormatError("MNIST labels must be digits from 0 through 9.")
    return labels


def load_mnist(
    directory: str | Path, split: str = "train"
) -> tuple[np.ndarray, np.ndarray]:
    """Load an MNIST split from the standard four IDX files in a directory."""
    names = {
        "train": ("train-images.idx3-ubyte", "train-labels.idx1-ubyte"),
        "test": ("t10k-images.idx3-ubyte", "t10k-labels.idx1-ubyte"),
    }
    if split not in names:
        raise ValueError("split must be 'train' or 'test'.")

    root = Path(directory)
    image_path, label_path = (root / name for name in names[split])
    images = load_mnist_images(image_path)
    labels = load_mnist_labels(label_path)
    if len(images) != len(labels):
        raise DatasetFormatError(
            f"image count ({len(images)}) does not match label count ({len(labels)})."
        )
    return images, labels
