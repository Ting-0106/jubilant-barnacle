# pip install pygame

import pygame
import random
import sys

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
CYAN = (0, 255, 255)
YELLOW = (255, 255, 0)

PLAYER_WIDTH = 60
PLAYER_HEIGHT = 40
PLAYER_SPEED = 5
PLAYER_COLOR = CYAN

BULLET_WIDTH = 5
BULLET_HEIGHT = 15
BULLET_SPEED = 7
BULLET_COLOR = YELLOW

ASTEROID_MIN_SIZE = 20
ASTEROID_MAX_SIZE = 60
ASTEROID_MIN_SPEED = 2
ASTEROID_MAX_SPEED = 5
ASTEROID_SPAWN_RATE = 25

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("太空射击游戏")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((PLAYER_WIDTH, PLAYER_HEIGHT))
        self.image.fill(PLAYER_COLOR)
        pygame.draw.polygon(self.image, BLUE, [
            (0, PLAYER_HEIGHT),
            (PLAYER_WIDTH // 2, 0),
            (PLAYER_WIDTH, PLAYER_HEIGHT)
        ])
        self.rect = self.image.get_rect()
        self.rect.centerx = SCREEN_WIDTH // 2
        self.rect.bottom = SCREEN_HEIGHT - 20
        self.speed = PLAYER_SPEED

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < SCREEN_WIDTH:
            self.rect.x += self.speed

    def shoot(self):
        bullet = Bullet(self.rect.centerx, self.rect.top)
        return bullet


class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((BULLET_WIDTH, BULLET_HEIGHT))
        self.image.fill(BULLET_COLOR)
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.speed = BULLET_SPEED

    def update(self):
        self.rect.y -= self.speed
        if self.rect.bottom < 0:
            self.kill()


class Asteroid(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.size = random.randint(ASTEROID_MIN_SIZE, ASTEROID_MAX_SIZE)
        self.image = pygame.Surface((self.size, self.size))
        self.image.fill(RED)
        pygame.draw.circle(self.image, (150, 0, 0), 
                           (self.size // 2, self.size // 2), self.size // 2)
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, SCREEN_WIDTH - self.size)
        self.rect.y = random.randint(-100, -50)
        self.speed = random.randint(ASTEROID_MIN_SPEED, ASTEROID_MAX_SPEED)

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > SCREEN_HEIGHT:
            self.kill()


def draw_text(text, x, y, color=WHITE):
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    text_rect.midtop = (x, y)
    screen.blit(text_surface, text_rect)


def show_start_screen():
    screen.fill(BLACK)
    draw_text("太空射击游戏", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4)
    draw_text("方向键左右移动, 空格键射击", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    draw_text("按任意键开始", SCREEN_WIDTH // 2, SCREEN_HEIGHT * 3 // 4)
    pygame.display.flip()
    waiting = True
    while waiting:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYUP:
                waiting = False


def show_game_over_screen(score):
    screen.fill(BLACK)
    draw_text("游戏结束!", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4)
    draw_text(f"得分: {score}", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    draw_text("按任意键重新开始", SCREEN_WIDTH // 2, SCREEN_HEIGHT * 3 // 4)
    pygame.display.flip()
    waiting = True
    while waiting:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYUP:
                waiting = False


def main():
    while True:
        show_start_screen()
        
        all_sprites = pygame.sprite.Group()
        bullets = pygame.sprite.Group()
        asteroids = pygame.sprite.Group()
        
        player = Player()
        all_sprites.add(player)
        
        score = 0
        frame_count = 0
        game_over = False
        
        while not game_over:
            frame_count += 1
            clock.tick(FPS)
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        bullet = player.shoot()
                        all_sprites.add(bullet)
                        bullets.add(bullet)
            
            if frame_count % ASTEROID_SPAWN_RATE == 0:
                asteroid = Asteroid()
                all_sprites.add(asteroid)
                asteroids.add(asteroid)
            
            all_sprites.update()
            
            hits = pygame.sprite.groupcollide(asteroids, bullets, True, True)
            for hit in hits:
                score += 10
            
            if pygame.sprite.spritecollideany(player, asteroids):
                game_over = True
            
            screen.fill(BLACK)
            all_sprites.draw(screen)
            draw_text(f"得分: {score}", SCREEN_WIDTH // 2, 10)
            
            pygame.display.flip()
        
        show_game_over_screen(score)


if __name__ == "__main__":
    main()
