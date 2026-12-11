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


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--index",
        type=int,
        default=0,
        help="Which image to display"
    )
    args = parser.parse_args()

    image_path = Path(
        r"C:\Users\kumar1272\Neural Network c++\Dataset\MNIST\t10k-images-idx3-ubyte\t10k-images-idx3-ubyte"
    )

    images = load_mnist_images(image_path)

    if not 0 <= args.index < len(images):
        parser.error(f"Index must be between 0 and {len(images) - 1}")

    image = images[args.index]

    plt.imshow(image, cmap="gray")
    plt.title(f"MNIST Image #{args.index}")
    plt.axis("off")
    plt.show()


if __name__ == "__main__":
    main()