
import sys
from pathlib import Path

import pygame
import numpy as np

project_root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(project_root))

import neural_network_cpp as nn  # type: ignore


# ---------------- CONFIGURATION ----------------

WIDTH, HEIGHT = 900, 600
FPS = 60

GRID_SIZE = 28
CELL_SIZE = 14

GRID_X = 50
GRID_Y = 100

BG = (24, 26, 32)
PANEL = (34, 37, 45)
WHITE = (240, 240, 240)
GRAY = (110, 115, 125)
ACCENT = (80, 170, 255)
GREEN = (70, 210, 130)

# ---------------- MODEL ----------------

config = nn.NNConfig()
config.input_size = GRID_SIZE * GRID_SIZE
config.hidden_size = 256
config.num_hidden_layers = 2
config.output_size = 10
config.activation = "relu"

model = nn.Model(config)


# ---------------- CANVAS ----------------

class DrawingCanvas:

    def __init__(self):
        self.pixels = np.zeros(
            (GRID_SIZE, GRID_SIZE),
            dtype=np.float64
        )

    def clear(self):
        self.pixels.fill(0)

    def draw(self, mouse_pos):
        mx, my = mouse_pos

        gx = (mx - GRID_X) // CELL_SIZE
        gy = (my - GRID_Y) // CELL_SIZE

        if 0 <= gx < GRID_SIZE and 0 <= gy < GRID_SIZE:
            # Brush
            for dx, dy in [
                (0, 0),
                (1, 0),
                (-1, 0),
                (0, 1),
                (0, -1)
            ]:
                x, y = gx + dx, gy + dy

                if 0 <= x < GRID_SIZE and 0 <= y < GRID_SIZE:
                    self.pixels[y, x] = 1.0

    def draw_grid(self, screen):

        for y in range(GRID_SIZE):
            for x in range(GRID_SIZE):

                value = self.pixels[y, x]
                shade = int(value * 255)

                rect = pygame.Rect(
                    GRID_X + x * CELL_SIZE,
                    GRID_Y + y * CELL_SIZE,
                    CELL_SIZE - 1,
                    CELL_SIZE - 1
                )

                pygame.draw.rect(
                    screen,
                    (shade, shade, shade),
                    rect
                )

        pygame.draw.rect(
            screen,
            GRAY,
            (
                GRID_X,
                GRID_Y,
                GRID_SIZE * CELL_SIZE,
                GRID_SIZE * CELL_SIZE
            ),
            2
        )

    def get_input(self):
        # Flatten 28x28 into 784 values.
        return self.pixels.flatten().tolist()


# ---------------- UI ----------------

def draw_button(screen, rect, text, mouse_pos):

    hovered = rect.collidepoint(mouse_pos)

    color = ACCENT if hovered else PANEL

    pygame.draw.rect(
        screen,
        color,
        rect,
        border_radius=8
    )

    label = FONT.render(text, True, WHITE)

    screen.blit(
        label,
        label.get_rect(center=rect.center)
    )


def draw_predictions(screen, result, prediction):

    title = FONT.render(
        "Output neurons",
        True,
        WHITE
    )

    screen.blit(title, (520, 100))

    for i, value in enumerate(result[0]):

        y = 145 + i * 35

        label = SMALL_FONT.render(
            str(i),
            True,
            WHITE
        )

        screen.blit(label, (520, y))

        bar_rect = pygame.Rect(550, y, 250, 18)

        pygame.draw.rect(screen, PANEL, bar_rect)

        # Raw outputs are not probabilities.
        # Scale bars only for visualization.
        maximum = max(
            max(abs(v) for v in result[0]),
            1e-8
        )

        normalized = max(0.0, float(value) / maximum)

        width = int(250 * normalized)

        color = GREEN if i == prediction else ACCENT

        pygame.draw.rect(
            screen,
            color,
            (550, y, width, 18),
            border_radius=4
        )


# ---------------- MAIN ----------------

def main():

    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("C++ Neural Network - MNIST")

    clock = pygame.time.Clock()

    global FONT, SMALL_FONT

    FONT = pygame.font.SysFont("Arial", 23, bold=True)
    SMALL_FONT = pygame.font.SysFont("Arial", 17)

    canvas = DrawingCanvas()

    prediction = None
    result = None

    clear_button = pygame.Rect(50, 510, 140, 45)
    predict_button = pygame.Rect(210, 510, 140, 45)

    running = True

    while running:

        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:

                if event.button == 1:

                    if clear_button.collidepoint(mouse_pos):
                        canvas.clear()
                        prediction = None
                        result = None

                    elif predict_button.collidepoint(mouse_pos):

                        input_data = [canvas.get_input()]

                        result = model.forward(input_data)

                        prediction = max(
                            range(len(result[0])),
                            key=lambda i: result[0][i] # pyright: ignore[reportOptionalSubscript]
                        )

            if event.type == pygame.MOUSEMOTION:

                if pygame.mouse.get_pressed()[0]:
                    if not clear_button.collidepoint(mouse_pos) and \
                       not predict_button.collidepoint(mouse_pos):
                        canvas.draw(mouse_pos)

        screen.fill(BG)

        # Header
        title = FONT.render(
            "Neural Network - Digit Recognition",
            True,
            WHITE
        )

        screen.blit(title, (50, 35))

        subtitle = SMALL_FONT.render(
            "Draw a digit using your mouse",
            True,
            GRAY
        )

        screen.blit(subtitle, (50, 70))

        # Canvas
        canvas.draw_grid(screen)

        # Buttons
        draw_button(
            screen,
            clear_button,
            "Clear",
            mouse_pos
        )

        draw_button(
            screen,
            predict_button,
            "Predict",
            mouse_pos
        )

        # Prediction
        pygame.draw.rect(
            screen,
            PANEL,
            (500, 400, 300, 110),
            border_radius=10
        )

        screen.blit(
            FONT.render("Prediction", True, WHITE),
            (520, 415)
        )

        if prediction is not None:

            digit = pygame.font.SysFont(
                "Arial", 55, bold=True
            )

            screen.blit(
                digit.render(str(prediction), True, GREEN),
                (700, 425)
            )

        else:

            screen.blit(
                FONT.render("--", True, GRAY),
                (700, 435)
            )

        if result is not None:
            draw_predictions(screen, result, prediction)

        # Footer
        screen.blit(
            SMALL_FONT.render(
                "Random weights - model is not trained yet",
                True,
                (240, 170, 90)
            ),
            (400, 550)
        )

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
