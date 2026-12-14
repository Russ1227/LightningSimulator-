import pygame

pygame.init()

# Makes the window
screen = pygame.display.set_mode((900, 600))
pygame.display.set_caption("Lightning Simulator")

running = True
clock = pygame.time.Clock()
points = []
start = None

# Game loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            # Left click to place a point
            if event.button == 1:
                points.append(event.pos)

            # Right click to place the starting point
            elif event.button == 3:
                start = event.pos

    screen.fill((15, 15, 25))

    # Draw white points
    for point in points:
        pygame.draw.circle(screen, (255, 255, 255), point, 5)

    # Draw the starting point
    if start is not None:
        pygame.draw.circle(screen, (255, 255, 0), start, 7)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()