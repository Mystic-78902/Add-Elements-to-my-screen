import pygame
import sys

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Game Screen")
font = pygame.font.SysFont(None, 48)
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (255, 0, 0), (300, 200, 200, 100))
    text = font.render("Hello, Pygame!", True, (255, 255, 255))
    screen.blit(text, (280, 150))
    pygame.display.flip()
    clock.tick(60)
