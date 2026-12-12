import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import sys

project_root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(project_root / "python"))

from neural_network import load_mnist


def main():
    parser = argparse.ArgumentParser(description="Display an MNIST test image.")
    parser.add_argument("--index", type=int, default=20, help="Image index to display.")
    args = parser.parse_args()

    images, labels = load_mnist(project_root / "Dataset" / "MNIST", split="test")
    if not 0 <= args.index < len(images):
        parser.error(f"index must be between 0 and {len(images) - 1}.")

    image = images[args.index]

    plt.imshow(image, cmap="gray")
    plt.title(f"label: {labels[args.index]}")
    plt.axis("off")
    plt.show()


if __name__ == "__main__":
    main()