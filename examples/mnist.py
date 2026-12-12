
import sys
from pathlib import Path

import pygame
import numpy as np

project_root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(project_root / "python"))

from neural_network import NNConfig, Model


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

config = NNConfig(
    input_size=GRID_SIZE * GRID_SIZE,
    hidden_size=256,
    num_hidden_layers=2,
    output_size=10,
)

model = Model(config)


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

    maximum = max(
        max(abs(float(v)) for v in result[0]),
        1e-8
    )

    for i, value in enumerate(result[0]):

        y = 145 + i * 27

        label = SMALL_FONT.render(
            str(i),
            True,
            WHITE
        )

        screen.blit(label, (520, y))

        # Background bar
        bar_rect = pygame.Rect(550, y, 250, 18)

        pygame.draw.rect(
            screen,
            PANEL,
            bar_rect,
            border_radius=4
        )

        # Normalize output for visualization
        normalized = max(
            0.0,
            min(1.0, float(value) / maximum)
        )

        width = int(250 * normalized)

        color = GREEN if i == prediction else ACCENT

        pygame.draw.rect(
            screen,
            color,
            (550, y, width, 18),
            border_radius=4
        )


# ---------------- SCALING ----------------

def get_viewport(window_size):

    window_width, window_height = window_size

    # Preserve original aspect ratio
    scale = min(
        window_width / WIDTH,
        window_height / HEIGHT
    )

    scaled_width = int(WIDTH * scale)
    scaled_height = int(HEIGHT * scale)

    # Center application inside window
    offset_x = (window_width - scaled_width) // 2
    offset_y = (window_height - scaled_height) // 2

    return (
        scale,
        offset_x,
        offset_y,
        scaled_width,
        scaled_height
    )


def to_virtual(pos, window_size):

    scale, offset_x, offset_y, _, _ = get_viewport(window_size)

    # Ignore mouse positions outside the application
    virtual_x = int((pos[0] - offset_x) / scale)
    virtual_y = int((pos[1] - offset_y) / scale)

    return virtual_x, virtual_y


# ---------------- MAIN ----------------

def main():

    pygame.init()

    # Resizable window
    window = pygame.display.set_mode(
        (WIDTH, HEIGHT),
        pygame.RESIZABLE
    )

    pygame.display.set_caption(
        "C++ Neural Network - MNIST"
    )

    # Fixed virtual resolution
    screen = pygame.Surface((WIDTH, HEIGHT))

    clock = pygame.time.Clock()

    global FONT, SMALL_FONT

    FONT = pygame.font.SysFont(
        "Arial", 23, bold=True
    )

    SMALL_FONT = pygame.font.SysFont(
        "Arial", 17
    )

    canvas = DrawingCanvas()

    prediction = None
    result = None

    # Buttons
    clear_button = pygame.Rect(50, 510, 140, 45)
    predict_button = pygame.Rect(210, 510, 140, 45)

    running = True

    while running:

        window_size = window.get_size()

        mouse_pos = to_virtual(
            pygame.mouse.get_pos(),
            window_size
        )

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            # Window resize
            if event.type == pygame.VIDEORESIZE:

                window = pygame.display.set_mode(
                    event.size,
                    pygame.RESIZABLE
                )

            # Mouse clicks
            if event.type == pygame.MOUSEBUTTONDOWN:

                if event.button == 1:

                    pos = to_virtual(
                        event.pos,
                        window.get_size()
                    )

                    # Clear button
                    if clear_button.collidepoint(pos):

                        canvas.clear()
                        prediction = None
                        result = None

                    # Predict button
                    elif predict_button.collidepoint(pos):

                        input_data = [canvas.get_input()]

                        result = model.forward(input_data)

                        prediction = max(
                            range(len(result[0])),
                            key=lambda i: result[0][i] # pyright: ignore[reportOptionalSubscript]
                        )

            # Drawing
            if event.type == pygame.MOUSEMOTION:

                if pygame.mouse.get_pressed()[0]:

                    pos = to_virtual(
                        event.pos,
                        window.get_size()
                    )

                    if not clear_button.collidepoint(pos) and \
                       not predict_button.collidepoint(pos):

                        canvas.draw(pos)

        # ---------------- RENDER ----------------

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

        # Drawing canvas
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

        # Output neurons
        if result is not None:
            draw_predictions(
                screen,
                result,
                prediction
            )

        # Prediction panel
        pygame.draw.rect(
            screen,
            PANEL,
            (500, 435, 300, 75),
            border_radius=10
        )

        screen.blit(
            FONT.render("Prediction", True, WHITE),
            (520, 455)
        )

        digit = pygame.font.SysFont(
            "Arial", 40, bold=True
        )

        screen.blit(
            digit.render(str(prediction), True, GREEN),
            (700, 445)
        )

    

        # ---------------- SCALE TO WINDOW ----------------

        window_size = window.get_size()

        (
            scale,
            offset_x,
            offset_y,
            scaled_width,
            scaled_height
        ) = get_viewport(window_size)

        # Fill unused space
        window.fill(BG)

        # Scale while preserving aspect ratio
        scaled_surface = pygame.transform.smoothscale(
            screen,
            (scaled_width, scaled_height)
        )

        # Center the application
        window.blit(
            scaled_surface,
            (offset_x, offset_y)
        )

        pygame.display.flip()

        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
