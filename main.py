import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Click Falling Objects Game")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 100, 255)

DEADLINE_Y = HEIGHT - 50
DEADLINE_HEIGHT = 5

OBJ_WIDTH = 40
OBJ_HEIGHT = 40

font = pygame.font.SysFont(None, 36)


class FallingObject:
    def __init__(self):
        self.x = random.randint(0, WIDTH - OBJ_WIDTH)
        self.y = -OBJ_HEIGHT
        self.base_speed = 1    # Start slow
        self.rect = pygame.Rect(self.x, self.y, OBJ_WIDTH, OBJ_HEIGHT)
        self.color = BLUE

    def update(self, speed_multiplier):
        # Speed increases with multiplier
        speed = self.base_speed * speed_multiplier
        self.y += speed
        self.rect.y = self.y

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)


def draw_deadline(surface):
    pygame.draw.rect(surface, RED, (0, DEADLINE_Y, WIDTH, DEADLINE_HEIGHT))


def game_over_screen(surface):
    text = font.render("Game Over! Press ESC to Exit.", True, BLACK)
    surface.blit(text, (WIDTH // 6, HEIGHT // 2 - 20))


def main():
    clock = pygame.time.Clock()
    objects = []
    spawn_event = pygame.USEREVENT + 1
    pygame.time.set_timer(spawn_event, 1000)
    game_over = False
    score = 0

    while True:
        screen.fill(WHITE)
        draw_deadline(screen)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == spawn_event and not game_over:
                objects.append(FallingObject())

            if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                mouse_pos = event.pos
                for obj in objects[:]:
                    if obj.rect.collidepoint(mouse_pos):
                        objects.remove(obj)
                        score += 1  # Increase score on successful click
                        break

            if event.type == pygame.KEYDOWN:
                if game_over and event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

        if not game_over:
            # Calculate speed multiplier based on score, e.g., speed increases every 5 points
            speed_multiplier = 1 + (score // 5) * 0.2  # increases by 0.2 every 5 points

            for obj in objects[:]:
                obj.update(speed_multiplier)
                obj.draw(screen)

                if obj.y + OBJ_HEIGHT >= DEADLINE_Y:
                    game_over = True

        if game_over:
            game_over_screen(screen)

        # Display score on top-left
        score_text = font.render(f"Score: {score}", True, BLACK)
        screen.blit(score_text, (10, 10))

        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main()
