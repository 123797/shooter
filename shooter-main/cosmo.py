import pygame  
import sys
import random


width = 800
height = 600
window = pygame.display.set_mode((width, height))
pygame.display.set_caption('Cosmo-Shooter')

pygame.init()
pygame.mixer.init()


background = pygame.transform.scale(pygame.image.load('OIP.webp'), (width, height))
pygame.mixer.music.load('space.ogg')
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.7)
fire_sound = pygame.mixer.Sound('fire.ogg')
boom_sound = pygame.mixer.Sound('boom.ogg')

red = (255, 0, 0)
white = (255, 255, 255)
black = (0, 0, 0)
font_big = pygame.font.SysFont('Georgia', 70)
font_normal = pygame.font.SysFont('Arial', 32)

class GameSprite(pygame.sprite.Sprite):
    def __init__(self, sprite_image, width, height, x, y, speed_x, speed_y):
        pygame.sprite.Sprite.__init__(self)
        self.width = width
        self.height = height
        self.image = pygame.transform.scale(pygame.image.load(sprite_image), (self.width, self.height))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed_x = speed_x
        self.speed_y = speed_y

    def draw_image(self):
        window.blit(self.image, self.rect)

class Player(GameSprite):
    def __init__(self, sprite_image, width, height, x, y, speed_x, speed_y, hp):
        super().__init__(sprite_image, width, height, x, y, speed_x, speed_y)
        self.hp = hp

    def update(self):
        keys = pygame.key.get_pressed()
        
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= 5
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += 5
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= 5
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += 5

    def fire(self):
        new_bullet = Bullet('bomb.png', 20, 20, self.rect.centerx - 10, self.rect.top, 0, 7)
        bullets.add(new_bullet)
        fire_sound.play()

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed_y
        if self.rect.y < 0:
            self.kill()

class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed_y
        if self.rect.y > height:
            self.rect.y = random.randint(-150, -50)
            self.rect.x = random.randint(0, width - 80)

class Asteroid(GameSprite):
    def update(self):
        self.rect.x += self.speed_x
        if self.rect.x > width:
            self.rect.x = random.randint(-100, -50)
            self.rect.y = random.randint(0, height - 70)

player = Player('rocket.png', 100, 100, width // 2 - 50, height - 150, 0, 0, 3)

enemies = pygame.sprite.Group()
for i in range(5):
    enemy = Enemy('ufo.png', 80, 80, random.randint(0, width - 80), 
                  random.randint(-150, -50), 0, random.randint(1, 3))
    enemies.add(enemy)

asteroids = pygame.sprite.Group()
for i in range(3):
    asteroid = Asteroid('asteroid.png', 70, 70, random.randint(-150, -50), 
                       random.randint(0, height - 70), random.randint(2, 5), 0)
    asteroids.add(asteroid)

bullets = pygame.sprite.Group()

health_item = GameSprite('heart.png', 30, 30, random.randint(200, width - 200), 
                         random.randint(100, height - 200), 0, 0)

score = 0
game_over = False
finish = False
clock = pygame.time.Clock()
game = True

while game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if not finish:
                    player.fire()
            if event.key == pygame.K_r:
                if finish:
        
                    player.hp = 3
                    player.rect.x = width // 2 - 50
                    player.rect.y = height - 150
                    score = 0
                    finish = False
                    game_over = False
                    
                    enemies.empty()
                    for i in range(5):
                        enemy = Enemy('ufo.png', 80, 80, random.randint(0, width - 80), 
                                    random.randint(-150, -50), 0, random.randint(1, 3))
                        enemies.add(enemy)
                    
                    asteroids.empty()
                    for i in range(3):
                        asteroid = Asteroid('asteroid.png', 70, 70, random.randint(-150, -50), 
                                          random.randint(0, height - 70), random.randint(2, 5), 0)
                        asteroids.add(asteroid)
                    
                    bullets.empty()

    if not finish:
        window.blit(background, (0, 0))
        
        
        player.update()
        player.draw_image()
        
      
        for enemy in enemies:
            enemy.update()
        enemies.draw(window)
        
       
        for bullet in bullets:
            bullet.update()
        bullets.draw(window)
    
        for asteroid in asteroids:
            asteroid.update()
        asteroids.draw(window)
        
        
        health_item.draw_image()
        
       
        for enemy in enemies:
            if pygame.sprite.collide_rect(player, enemy):
                player.hp -= 1
                enemy.rect.y = random.randint(-150, -50)
                enemy.rect.x = random.randint(0, width - 80)
                boom_sound.play()
        
        
        for asteroid in asteroids:
            if pygame.sprite.collide_rect(player, asteroid):
                player.hp -= 1
                asteroid.rect.x = random.randint(-150, -50)
                asteroid.rect.y = random.randint(0, height - 70)
                boom_sound.play()
        
        for bullet in bullets:
            enemies_hit = pygame.sprite.spritecollide(bullet, enemies, True)
            if enemies_hit:
                bullet.kill()
                score += 10
                boom_sound.play()
                
                new_enemy = Enemy('ufo.png', 80, 80, random.randint(0, width - 80), 
                                random.randint(-150, -50), 0, random.randint(1, 3))
                enemies.add(new_enemy)
        
        
        if pygame.sprite.collide_rect(player, health_item):
            player.hp += 1
            health_item.rect.x = random.randint(200, width - 200)
            health_item.rect.y = random.randint(100, height - 200)
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        if player.hp <= 0:
            finish = True
            game_over = True
    else:
       
        
        window.blit(background, (0, 0))
        
        if game_over:
            game_over_text = font_big.render('GAME OVER!', True, red)
            window.blit(game_over_text, (width // 2 - 220, height // 2 - 100))
        
        final_score_text = font_normal.render(f'Финальный счёт: {score}', True, black)
        restart_text = font_normal.render('Нажмите R для перезапуска', True, black)
        
        window.blit(final_score_text, (width // 2 - 180, height // 2))
        window.blit(restart_text, (width // 2 - 200, height // 2 + 60))
    
    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()