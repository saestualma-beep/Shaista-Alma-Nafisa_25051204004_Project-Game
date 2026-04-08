import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 600, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🐱 Cat Survival")

clock = pygame.time.Clock()

WHITE = (255, 255, 255)
RED = (255, 50, 50)
BLACK = (0, 0, 0)

font = pygame.font.SysFont("Arial", 24)
big_font = pygame.font.SysFont("Arial", 50)

class GameObject:
    def __init__(self, x, y, w, h, image_path):
        self.x = x
        self.y = y
        self.w = w
        self.h = h

        try:
            self.image = pygame.image.load(image_path).convert_alpha()
            self.image = pygame.transform.scale(self.image, (w, h))
        except:
            # fallback kalau gambar tidak ada
            self.image = pygame.Surface((w, h))
            self.image.fill((255, 0, 0))

    def draw(self):
        screen.blit(self.image, (self.x, self.y))

class Player(GameObject):
    def __init__(self):
        super().__init__(WIDTH//2 - 35, HEIGHT-80, 70, 70, "cat.png")
        self.speed = 6
        self.hp = 3

    def move(self, keys):
        if keys[pygame.K_LEFT] and self.x > 0:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] and self.x < WIDTH - self.w:
            self.x += self.speed

class Enemy(GameObject):
    def __init__(self):
        super().__init__(random.randint(0, WIDTH-60), -60, 60, 60, "enemy.png")
        self.speed = random.randint(3, 7)

    def update(self):
        self.y += self.speed
        if self.y > HEIGHT:
            self.reset()

    def reset(self):
        self.y = -60
        self.x = random.randint(0, WIDTH - self.w)
        self.speed = random.randint(3, 7)

class Star:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(0, HEIGHT)
        self.speed = random.randint(1, 3)

    def update(self):
        self.y += self.speed
        if self.y > HEIGHT:
            self.y = 0
            self.x = random.randint(0, WIDTH)

    def draw(self):
        pygame.draw.circle(screen, WHITE, (self.x, self.y), 2)

def is_collision(p, e):
    return (p.x < e.x + e.w and
            p.x + p.w > e.x and
            p.y < e.y + e.h and
            p.y + p.h > e.y)

def game():
    player = Player()
    enemies = [Enemy() for _ in range(5)]
    stars = [Star() for _ in range(50)]

    score = 0
    game_over = False

    while True:
        clock.tick(60)
        screen.fill(BLACK)

    
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if game_over and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return  # restart game

        
        for star in stars:
            star.update()
            star.draw()

        
        if not game_over:
            keys = pygame.key.get_pressed()
            player.move(keys)

            for enemy in enemies:
                enemy.update()

                if is_collision(player, enemy):
                    player.hp -= 1
                    enemy.reset()

            score += 1

            if player.hp <= 0:
                game_over = True

       
        player.draw()
        for enemy in enemies:
            enemy.draw()

        
        hp_text = font.render(f"HP: {player.hp}", True, WHITE)
        score_text = font.render(f"Score: {score}", True, WHITE)

        screen.blit(hp_text, (10, 10))
        screen.blit(score_text, (10, 40))

        
        if game_over:
            text = big_font.render("GAME OVER", True, RED)
            retry = font.render("Press R to Restart", True, WHITE)

            screen.blit(text, (WIDTH//2 - 150, HEIGHT//2 - 50))
            screen.blit(retry, (WIDTH//2 - 110, HEIGHT//2 + 20))

        pygame.display.update()

while True:
    game()