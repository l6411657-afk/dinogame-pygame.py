import pygame
from sys import exit
import random

# Game settings
GAME_WIDTH = 750
GAME_HEIGHT = 250

JUMP_VELOCITY = -10
GRAVITY = 0.5
CACTUS_SPEED = -8


class Block(pygame.Rect):
    def __init__(self, coordinates, size, image):
        super().__init__(coordinates, size)
        self.image = image
        self.velocity_x = 0
        self.velocity_y = 0


pygame.init()

window = pygame.display.set_mode((GAME_WIDTH, GAME_HEIGHT))
pygame.display.set_caption("Chrome Dinosaur Game")
clock = pygame.time.Clock()

# Fonts
game_font = pygame.font.SysFont("Courier", 20)
game_over_font = pygame.font.Font(None, 48)

# Images
DINO_IMAGE = pygame.transform.scale(
    pygame.image.load("dino.png"),
    (88, 94)
)

CACTUS1_IMAGE = pygame.transform.scale(
    pygame.image.load("cactus1.png"),
    (34, 70)
)

CACTUS2_IMAGE = pygame.transform.scale(
    pygame.image.load("cactus2.png"),
    (69, 70)
)

CACTUS3_IMAGE = pygame.transform.scale(
    pygame.image.load("cactus3.png"),
    (102, 70)
)

CACTUS_IMAGES = [
    CACTUS1_IMAGE,
    CACTUS2_IMAGE,
    CACTUS3_IMAGE
]

GROUND_Y = GAME_HEIGHT - DINO_IMAGE.get_height()

# Dino
dino = Block(
    (50, GROUND_Y),
    DINO_IMAGE.get_size(),
    DINO_IMAGE
)

# Game variables
cactus_list = []
last_place_cactus_time = 0
game_over = False
score = 0


def place_cactus():
    image = random.choice(CACTUS_IMAGES)

    cactus = Block(
        (GAME_WIDTH, GAME_HEIGHT - image.get_height()),
        image.get_size(),
        image
    )

    cactus.velocity_x = CACTUS_SPEED
    cactus_list.append(cactus)


def move():
    global game_over, score

    score += 1

    # Gravity
    dino.velocity_y += GRAVITY
    dino.y += dino.velocity_y

    if dino.y > GROUND_Y:
        dino.y = GROUND_Y
        dino.velocity_y = 0

    # Move cactuses
    for cactus in cactus_list:
        cactus.x += cactus.velocity_x

        if dino.colliderect(cactus):
            game_over = True

    # Remove off-screen cactuses
    cactus_list[:] = [
        cactus for cactus in cactus_list
        if cactus.right > 0
    ]


def draw():
    window.fill((220, 220, 220))

    # Ground
    pygame.draw.line(
        window,
        (0, 0, 0),
        (0, GAME_HEIGHT - 1),
        (GAME_WIDTH, GAME_HEIGHT - 1),
        2
    )

    # Score
    score_text = game_font.render(
        f"Score: {score}",
        True,
        (0, 0, 0)
    )
    window.blit(score_text, (10, 10))

    # Dino
    window.blit(dino.image, dino)

    # Cactuses
    for cactus in cactus_list:
        window.blit(cactus.image, cactus)

    # Game Over
    if game_over:
        game_over_text = game_over_font.render(
            "GAME OVER",
            True,
            (255, 0, 0)
        )
        window.blit(game_over_text, (240, 100))


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if (
            event.type == pygame.KEYDOWN
            and event.key == pygame.K_SPACE
            and not game_over
        ):
            if dino.y >= GROUND_Y:
                dino.velocity_y = JUMP_VELOCITY

    if not game_over:
        now = pygame.time.get_ticks()

        if now - last_place_cactus_time >= 1000:
            place_cactus()
            last_place_cactus_time = now

        move()

    draw()

    pygame.display.update()
    clock.tick(60)