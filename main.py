from tracemalloc import start

from pygame import *
from config import *
from random import randint

init()

screen = display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
clock = time.Clock()

player_rect = Rect(150, WINDOW_HEIGHT / 2 - PLAYER_SIZE, PLAYER_SIZE, PLAYER_SIZE)

velocity_y = 0

def spawn_pipe():
    pipes = []
    start_x = WINDOW_WIDTH
    for _ in range(count):
        height = randint(MIN_PIPE_HEIGHT, MAX_PIPE_HEIGHT)
        top_pipe = Rect(start_x, height + GAP, PIPE_WIDTH, WINDOW_HEIGHT - height - GAP)
        pipes.extend([top_pipe, bottom_pipe])
        start_x += DISTANCE
    return pipes

while True:
    for e in event.get():
        if e.type == QUIT:
            quit()

    velocity_y += GRAVITY
    player_rect.y += velocity_y

    keys = key.get_pressed()
    if keys[K_SPACE]:
        velocity_y = -JUMP_SPEED

    screen.fill(BACKGROUND_COLOR)
    draw.rect(screen, PALYER_COLOR, player_rect)
    display.update()
    clock.tick(FPS)
