import pygame
import random
import sys

WIDTH = 800
HEIGHT = 600
FPS = 60
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0,255,0)

class Player:

    def __init__(self):
        self.width = 40
        self.height = 50
        self.x = WIDTH // 2
        self.y = HEIGHT - 70
        self.speed = 6
        self.lives = 3
        self.invincible = False
        self.invincible_time = 0

    def update(self):
        self.update_invincible()
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed

        if self.x < self.width // 2:
            self.x = self.width // 2

        if self.x > WIDTH - self.width // 2:
            self.x = WIDTH - self.width // 2
    def draw(self, screen):
        points = [
            (self.x, self.y),
            (self.x - self.width // 2, self.y + self.height),
            (self.x + self.width // 2, self.y + self.height)
        ]

        color = GREEN
        if self.invincible:
            blink = (pygame.time.get_ticks() // 100) % 2 == 0
            color = WHITE if blink else GREEN

        pygame.draw.polygon(screen, color, points)

    def hit(self):

        if self.invincible:
            return

        self.lives -= 1

        self.invincible = True

        self.invincible_time = pygame.time.get_ticks()

    def update_invincible(self):

        if self.invincible:

            now = pygame.time.get_ticks()

            if now - self.invincible_time >= 500:

                self.invincible = False

    def get_rect(self):
        return pygame.Rect(
            self.x - self.width // 2,
            self.y,
            self.width,
            self.height
        )
class Enemy:

    def __init__(self, speed):

        self.size = 35

        self.x = random.randint(0, WIDTH - self.size)

        self.y = -self.size

        self.speed = speed

        self.rect = pygame.Rect(
            self.x,
            self.y,
            self.size,
            self.size
        )

    def update(self):

        self.y += self.speed

        self.rect.y = self.y

    def draw(self, screen):

        pygame.draw.rect(
            screen,
            (255, 0, 0),
            self.rect
        )

    def is_out(self):
        return self.y > HEIGHT
class Star:

    def __init__(self):

        self.size = 20

        self.x = random.randint(0, WIDTH - self.size)

        self.y = -self.size

        self.speed = 3

        self.rect = pygame.Rect(
            self.x,
            self.y,
            self.size,
            self.size
        )

    def update(self):

        self.y += self.speed

        self.rect.y = self.y

    def draw(self, screen):

        pygame.draw.circle(
            screen,
            (255, 255, 0),
            self.rect.center,
            self.size // 2
        )

    def is_out(self):

        return self.y > HEIGHT
class Game:
    def __init__(self):
        pygame.init()
        self.player = Player()
        self.enemies = []

        self.enemy_speed = 3

        self.enemy_timer = 0

        self.enemy_interval = 800
        self.stars = []
        self.star_timer = 0
        self.star_interval = 500
        self.score = 0
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("星尘逃脱")
        self.clock = pygame.time.Clock()
        self.running = True
        self.game_over = False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self):
        self.player.update()
        now = pygame.time.get_ticks()

        if now - self.enemy_timer >= self.enemy_interval:

            self.enemy_timer = now

            self.enemies.append(
            Enemy(self.enemy_speed)
            )

        if now - self.star_timer >= self.star_interval:

            self.star_timer = now

            self.stars.append(Star())

        for enemy in self.enemies:
            enemy.update()
        for star in self.stars:
            star.update()


        self.enemies = [
        enemy
        for enemy in self.enemies
        if not enemy.is_out()
        ]
        player_rect = self.player.get_rect()

        self.stars = [
        star
        for star in self.stars
        if not star.is_out()
        ]

        for star in self.stars[:]:
            if player_rect.colliderect(star.rect):
                self.score += 1
                self.stars.remove(star)

        for enemy in self.enemies[:]:
            if player_rect.colliderect(enemy.rect):
                self.player.hit()
                self.enemies.remove(enemy)
    def draw(self):
        self.screen.fill(BLACK)

        for enemy in self.enemies:
            enemy.draw(self.screen)
        
        for star in self.stars:
            star.draw(self.screen)
        
        self.player.draw(self.screen)
        font = pygame.font.SysFont(None, 30)

        score_text = font.render(
            f"Score: {self.score}",
            True,
            WHITE
            )

        life_text = font.render(
        f"Lives: {self.player.lives}",
            True,
            WHITE
            )

        self.screen.blit(score_text, (10, 10))
        self.screen.blit(life_text, (10, 40))
        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()