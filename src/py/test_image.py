import struct
import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def load_mnist_images(file_path: Path):
    with open(file_path, "rb") as file:
        magic, num_images, rows, cols = struct.unpack(">IIII", file.read(16))

        if magic != 2051:
            raise ValueError("Invalid MNIST image file.")

        images = np.frombuffer(file.read(), dtype=np.uint8)
        images = images.reshape(num_images, rows, cols)

    return images

def load_mnist_labels(file_path: Path):
    with open(file_path, "rb") as file:
        magic, num_labels = struct.unpack(">II", file.read(8))

        if magic != 2049:
            raise ValueError("Invalid MNIST label file.")

        labels = np.frombuffer(file.read(), dtype=np.uint8)

    return labels

def main():
    arg  =20

    project_root = Path(__file__).resolve().parents[2]
    candidates = [
        project_root / "Dataset" / "MNIST" / "t10k-images.idx3-ubyte",
        project_root / "Dataset" / "MNIST"
        / "t10k-images-idx3-ubyte"
        / "t10k-images-idx3-ubyte",
    ]
    candidates_labels = [
            project_root / "Dataset" / "MNIST" / "t10k-labels.idx1-ubyte",
            project_root / "Dataset" / "MNIST"
            / "t10k-labels-idx1-ubyte"
            / "t10k-labels-idx1-ubyte",
        ]
    image_path = next((path for path in candidates if path.is_file()), None)
    label_path = next((path for path in candidates_labels if path.is_file()), None)
    if image_path is None:
        raise FileNotFoundError(
            "MNIST test images were not found. Place t10k-images.idx3-ubyte "
            "under Dataset/MNIST/."
        )

    if label_path is None:
        raise FileNotFoundError(
            "MNIST test labels were not found. Place t10k-labels.idx1-ubyte "
            "under Dataset/MNIST/."
        )

    images = load_mnist_images(image_path)
    labels = load_mnist_labels(label_path)
    

    image = images[arg]

    plt.imshow(image, cmap="gray")
    plt.title(f"label: {labels[arg]}")
    plt.axis("off")
    plt.show()


if __name__ == "__main__":
    main()