import pygame
from prim import prim

pygame.init()
pygame.mixer.init()
# it only let me play 8 sounds at once. this fixes it so i can 
# spam space and break my speakers :D
pygame.mixer.set_num_channels(64)

# Load sound effects
lightning_sound = pygame.mixer.Sound("BOOM.wav")
click_sound = pygame.mixer.Sound("chime.wav")

lightning_sound.set_volume(4)
click_sound.set_volume(0.4)

# Makes the window
screen = pygame.display.set_mode((900, 600))
pygame.display.set_caption("Lightning Simulator")

running = True
clock = pygame.time.Clock()
points = []
start = None
edges = []

# Game loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            # Left click to place a point
            if event.button == 1:
                points.append(event.pos)
                edges = []
                click_sound.play()

            # Right click to place the starting point
            elif event.button == 3:
                start = event.pos
                edges = []
                click_sound.play()

        # Press space to generate lightning
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and start is not None:
                edges = prim(points, start)
                lightning_sound.play()

    screen.fill((15, 15, 25))

    # Draw connections
    for a, b in edges:
        pygame.draw.line(screen, (0, 150, 255), a, b, 2)

    # Draw white points
    for point in points:
        pygame.draw.circle(screen, (255, 255, 255), point, 5)

    # Draw the starting point
    if start is not None:
        pygame.draw.circle(screen, (255, 255, 0), start, 7)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()