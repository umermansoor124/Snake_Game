import pygame
import random
import os
import math

pygame.mixer.init()
pygame.init()

# COLORS
white = (255, 255, 255)
red = (255, 0, 0)
green = (0, 255, 0)
yellow = (255, 255, 0)

# SCREEN
screen_width = 900
screen_height = 600
windowgame = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 55)

# SOUNDS
eat_sound = pygame.mixer.Sound('pop-39222.mp3')
gameover_sound = 'Resolution.mp3'
bg_music = 'Flutter.mp3'

# TEXT FUNCTION
def screen_text(text, color, x, y):
    screen_text = font.render(text, True, color)
    windowgame.blit(screen_text, [x, y])

# BACKGROUND GRADIENT
def draw_background():
    for i in range(screen_height):
        color = (i // 3, i // 4, i // 6)
        pygame.draw.line(windowgame, color, (0, i), (screen_width, i))

# SNAKE BODY DRAW (CIRCULAR, GLOW EFFECT)
def plot_snake(windowgame, snk_list, snake_size):
    for i, (x, y) in enumerate(snk_list):
        intensity = max(80, 255 - (len(snk_list) - i) * 10)
        body_color = (0, intensity, 0)
        pygame.draw.circle(windowgame, body_color, (x + snake_size // 2, y + snake_size // 2), snake_size // 2)

# WELCOME SCREEN
def welcome():
    exist_game = False
    pygame.mixer.music.load(bg_music)
    pygame.mixer.music.play(-1)
    while not exist_game:
        windowgame.fill((20, 20, 20))
        title = font.render("SNAKE GAME", True, (0, 255, 100))
        subtitle = pygame.font.SysFont(None, 35).render("Press SPACE to Play", True, (200, 200, 200))
        quit_text = pygame.font.SysFont(None, 30).render("Press Q to Quit", True, (180, 100, 100))
        windowgame.blit(title, (320, 250))
        windowgame.blit(subtitle, (350, 300))
        windowgame.blit(quit_text, (380, 340))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exist_game = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    pygame.mixer.music.stop()
                    pygame.mixer.music.play(-1)
                    game_loop()
                if event.key == pygame.K_q:
                    exist_game = True
        pygame.display.update()
        clock.tick(60)

# MAIN GAME LOOP
def game_loop():
    exist_game = False
    game_over = False
    snake_x = 45
    snake_y = 55
    velocity_x = 0
    velocity_y = 0
    snk_list = []
    snk_length = 1

    if not os.path.exists("hiscore.txt"):
        with open("hiscore.txt", "w") as f:
            f.write("0")
    with open("hiscore.txt", "r") as f:
        hiscore = f.read()

    food_x = random.randint(20, screen_width - 80)
    food_y = random.randint(20, screen_height - 80)
    score = 0
    init_velocity = 4
    snake_size = 20
    fps = 60

    # Load Apple Image
    apple_img = pygame.image.load("apple-removebg-preview.png")
    apple_img = pygame.transform.scale(apple_img, (40, 40))

    angle = 0  # For bounce animation

    while not exist_game:
        if game_over:
            with open("hiscore.txt", "w") as f:
                f.write(str(hiscore))

            # Fade animation
            for alpha in range(0, 255, 5):
                s = pygame.Surface((screen_width, screen_height))
                s.set_alpha(alpha)
                s.fill((255, 0, 0))
                windowgame.blit(s, (0, 0))
                pygame.display.update()
                pygame.time.delay(10)

            screen_text("GAME OVER", white, 300, 250)
            screen_text("Press ENTER to Restart", (200, 200, 200), 220, 320)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exist_game = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        welcome()
        else:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exist_game = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RIGHT:
                        velocity_x = init_velocity
                        velocity_y = 0
                    if event.key == pygame.K_LEFT:
                        velocity_x = -init_velocity
                        velocity_y = 0
                    if event.key == pygame.K_UP:
                        velocity_y = -init_velocity
                        velocity_x = 0
                    if event.key == pygame.K_DOWN:
                        velocity_y = init_velocity
                        velocity_x = 0
                    if event.key == pygame.K_q:
                        score += 50

            snake_x += velocity_x
            snake_y += velocity_y

            # Collision detection
            if abs(snake_x - food_x) < 25 and abs(snake_y - food_y) < 25:
                score += 10
                eat_sound.play()
                food_x = random.randint(20, screen_width - 80)
                food_y = random.randint(20, screen_height - 80)
                snk_length += 5
                if score > int(hiscore):
                    hiscore = score

            draw_background()

            # Score color animation
            if score < 50:
                score_color = green
            elif score < 100:
                score_color = yellow
            else:
                score_color = red

            screen_text(f"Score: {score}  Highscore: {hiscore}", score_color, 5, 5)

            # Animate Apple Bounce
            angle += 0.1
            bounce_y = int(math.sin(angle) * 5)
            windowgame.blit(apple_img, (food_x, food_y + bounce_y))

            head = [snake_x, snake_y]
            snk_list.append(head)
            if len(snk_list) > snk_length:
                del snk_list[0]

            if head in snk_list[:-1]:
                game_over = True
                pygame.mixer.music.stop()
                pygame.mixer.music.load(gameover_sound)
                pygame.mixer.music.play()

            if snake_x < 0 or snake_x > screen_width or snake_y < 0 or snake_y > screen_height:
                game_over = True
                pygame.mixer.music.stop()
                pygame.mixer.music.load(gameover_sound)
                pygame.mixer.music.play()

            plot_snake(windowgame, snk_list, snake_size)

        pygame.display.update()
        clock.tick(fps)

    pygame.quit()
    quit()

welcome()
