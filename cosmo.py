import pygame  
import sys
import random
width = 800
heigth = 600 
window = pygame.display.set_mode((width, heigth))
pygame.display.set_caption('Cosmo-Shooter')
background = pygame.transform.scale(pygame.image.load('OIP.webp'), (width, heigth))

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
            self.rect.x += self.speed_x
            self.rect.y += self.speed_y
    
        def fire(self):
            bullet = Bullet('bomb.png', 20, 20, self.rect.centerx - 10, self.rect.top, 0, 5)
            bullets.add(bullet)
class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed_y
        if self.rect.y < 0:
            self.kill()
        self.rect.y -= self.speed_y
        if self.rect.y < 0:
            self.kill()
    

pygame.init()
pygame.mixer.init()
pygame.mixer.music.load('space.ogg')
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.7)
fire_sound = pygame.mixer.Sound('fire.ogg')
boom_sound = pygame.mixer.Sound('boom.ogg')




Red = (255, 0, 0)
White = (255, 255, 255)

font_win = pygame.font.SysFont('Georgia', 70)
enemy_win = font_win.render('YOU WIN!', True, Red)
font_hp = pygame.font.SysFont('Arial', 32)
font_enemy = pygame.font.SysFont('Arial', 32)

player = Player('rocket.png', 100, 100, 100, 500, 0, 0, 3)
font_hp_ren = font_hp.render(f'оставшиеся жизни: {player.hp}', True, White)

ememeies = pygame.sprite.Group()
for i in range(5):
    enemy = GameSprite('ufo.png', 80, 80, random.randint(0, 700), random.randint(-150, -50), 0, random.randint(1, 3))
    ememeies.add(enemy)
      
bullets = pygame.sprite.Group()
for i in range(3):
    asteroid = GameSprite('asteroid.png', 70, 70, random.randint(500, 800), random.randint(-100, -50), 0, random.randint(1, 4))
health_points = GameSprite('heart.png', 30, 30, random.randint(200, 600), random.randint(100, 400), 0, 0)
bullets = pygame.sprite.Group()
asteroids = pygame.sprite.Group()
finish = False
game = True
clock = pygame.time.Clock()
fps = 10000

health_points = GameSprite('heart.png', 30, 30, random.randint(200, 600), random.randint(100, 400), 0, 0)
finish = False
while game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                player.fire()

    if not finish:
        window.blit(background, (0, 0))
        player.update()
        player.draw_image()
        ememeies.update()
        ememeies.draw(window)
        bullets.update()
        bullets.draw(window)
        health_points.draw_image()

        for enemy in ememeies:
            if pygame.sprite.collide_rect(player, enemy):
                player.hp -= 1
                enemy.rect.y = -40
                enemy.rect.x = random.randint(0, 700)
            if enemy.rect.y > heigth:
                enemy.rect.y = -40
                enemy.rect.x = random.randint(0, 700)

        for bullet in bullets:
            hit_enemies = pygame.sprite.spritecollide(bullet, ememeies, True)
            for enemy in hit_enemies:
                bullet.kill()

        if pygame.sprite.collide_rect(player, health_points):
            player.hp += 1
            health_points.rect.x = random.randint(200, 600)
            health_points.rect.y = random.randint(100, 400)

        font_hp_ren = font_hp.render(f'оставшиеся жизни: {player.hp}', True, White)
        font_enemy_ren = font_enemy.render(f'Осталось врагов: {len(ememeies)}', True, White)
        window.blit(font_hp_ren, (10, 10))

        if player.hp <= 0:
            finish = True
            window.blit(enemy_win, (250, 250))

    pygame.display.update()
    clock.tick(fps)
