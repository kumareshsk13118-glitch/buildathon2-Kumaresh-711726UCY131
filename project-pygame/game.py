import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Gravity Escape")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 30)

BLACK = (10, 10, 30)
WHITE = (255, 255, 255)
CYAN = (0, 220, 255)
RED = (255, 70, 70)
YELLOW = (255, 220, 0)

player = pygame.Rect(100, 220, 40, 40)
gravity = 1
velocity = 0
score = 0
game_over = False

obstacles = []
coins = []

for i in range(5):
    obstacles.append(
        pygame.Rect(400 + i * 200, random.randint(50, 400), 35, 80)
    )

for i in range(5):
    coins.append(
        pygame.Rect(500 + i * 200, random.randint(50, 430), 20, 20)
    )

running = True

while running:

    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                gravity *= -1

            if event.key == pygame.K_r and game_over:
                pygame.quit()
                sys.exit()

    if not game_over:

        velocity += 0.5 * gravity
        player.y += int(velocity)

        if player.top <= 0 or player.bottom >= HEIGHT:
            game_over = True

        for obstacle in obstacles:
            obstacle.x -= 5

            if obstacle.right < 0:
                obstacle.x = WIDTH + random.randint(100, 300)
                obstacle.y = random.randint(50, 400)

            if player.colliderect(obstacle):
                game_over = True

            pygame.draw.rect(screen, RED, obstacle)

        for coin in coins:
            coin.x -= 5

            if coin.right < 0:
                coin.x = WIDTH + random.randint(100, 300)
                coin.y = random.randint(50, 430)

            if player.colliderect(coin):
                score += 1
                coin.x = WIDTH + random.randint(300, 500)

            pygame.draw.ellipse(screen, YELLOW, coin)

        pygame.draw.rect(screen, CYAN, player)

        score_text = font.render(
            "Score: " + str(score), True, WHITE
        )
        screen.blit(score_text, (20, 20))

        instruction = font.render(
            "SPACE = Change Gravity", True, WHITE
        )
        screen.blit(instruction, (400, 20))

    else:
        text = font.render("GAME OVER!", True, RED)
        screen.blit(text, (300, 200))

        restart = font.render(
            "Press R to Exit", True, WHITE
        )
        screen.blit(restart, (300, 250))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()