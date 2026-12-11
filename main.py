from tokenize import generate_tokens
from tracemalloc import start

from pygame import *
from config import *
from random import randint

import sounddevice as sd
import numpy as np

init()

sr = 16000
block = 256
mic_level = 0.0

def audio_cb(indata, frames, time, status):
    global mic_level
    if status:
        return
    rms = float(np.sqrt(np.mean(indata ** 2)))
    mic_level = 0.85 * mic_level + 0.15 * rms

THRESH = 0.01
voice_colldown = 0

screen = display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
clock = time.Clock()

player_rect = Rect(150, WINDOW_HEIGHT / 2 - PLAYER_SIZE, PLAYER_SIZE, PLAYER_SIZE)

velocity_y = 0

count = 5

def spawn_pipe():
    pipes = []
    start_x = WINDOW_WIDTH
    for _ in range(count):
        height = randint(MIN_PIPE_HEIGHT, MAX_PIPE_HEIGHT)
        top_pipe = Rect(start_x, height + GAP, PIPE_WIDTH, WINDOW_HEIGHT - height - GAP)
        bottom_pipe = Rect(
                    start_x,
                    height + GAP,
                    PIPE_WIDTH,
                    WINDOW_HEIGHT - height - GAP
                )
        pipes.extend([top_pipe, bottom_pipe])
        start_x += DISTANCE
    return pipes

pipes = spawn_pipe()
lose = False

with sd.InputStream(
    samplerate=sr,
    channels=1,
    blocksize=block,
    callback=audio_cb
):

    while True:
        for e in event.get():
            if e.type == QUIT:
                quit()

        if not lose:
            if voice_colldown > 0:
                voice_colldown -= 1

            if mic_level > THRESH and voice_colldown == 0:
                velocity_y = -JUMP_SPEED
                voice_colldown = 12

            velocity_y += GRAVITY
            player_rect.y += velocity_y

            keys = key.get_pressed()
            if keys[K_SPACE]:
                velocity_y = -JUMP_SPEED

        else:
            player_rect.y += velocity_y
            velocity_y = GRAVITY

        screen.fill(BACKGROUND_COLOR)
        draw.rect(screen, PALYER_COLOR, player_rect)

        for pipe in pipes:
            if not lose:
                pipe.x -= PIPE_SPEED
                if player_rect.colliderect(pipe):
                    lose = True
                if pipe.right < 0:
                    pipes.remove(pipe)
                    continue
            draw.rect(screen, PIPE_COLOR, pipe)

        if len(pipes) < 8:
            pipes.extend(spawn_pipe())

        if lose:
            player_rect.y += velocity_y
            velocity_y *= 1.1
            if player_rect.bottom < WINDOW_HEIGHT:
                player_rect.bottom = WINDOW_HEIGHT
                velocity_y = 0
        if not lose:

            if player_rect.y >= WINDOW_HEIGHT - player_rect.h:
                lose = True
            if player_rect.y < 0:
                lose = True
                velocity_y = 0

        display.update()
        clock.tick(FPS)
