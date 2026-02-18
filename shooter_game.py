from pygame import *
from random import randint

window = display.set_mode((1500, 1000))

display.set_caption('Шутер')

background = transform.scale(image.load('galaxy.jpg'), (1500, 1000))
FPS = 80
clock = time.Clock()
game = True

mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
kick = mixer.Sound('fire.ogg')
num_l = 0
num_w = 0
font.init()
font = font.SysFont('Arial', 70)
win = font.render('YOU WIN!!!', True, (50,205,50))
lose = font.render('YOU LOSE!!!', True, (150, 34, 34))
wait_reload = font.render('Wait, reload...', True, (255,0,0))






class GameSprite(sprite.Sprite):
    def __init__(self, player_speed, player_x, player_y, player_image,x, y):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (x, y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Bullet(GameSprite):
    def update(self):
        if self.rect.y < 0:
            self.kill()
        else:
            self.rect.y -= self.speed


class Player(GameSprite):
    def __init__(self, player_speed, player_x, player_y, player_image,x, y):
        super().__init__(player_speed, player_x, player_y, player_image,x, y)
        self.bullets = sprite.Group()
        self.wait = 0
        self.wait1 = 0
        self.health = 3
        self.num_bullets = 5
    def shot(self):
        if self.wait1 % 240 != 0:
            window.blit(num_lose, (1000,700))
            self.wait1 += 1
        if self.num_bullets <= 0:
            if self.wait1 % 240 == 0:
                self.num_bullets = 5
        if self.wait % 30 == 0:
            self.bullets.add(Bullet(5, gamer.rect.x+45, 900, 'bullet.png', 15,30))
            kick.play()
            self.wait += 1
            self.num_bullets -= 1



    def update(self):
        if keys_pressed[K_a] and self.rect.x > 0:
            self.rect.x -= self.speed
        if keys_pressed[K_d] and self.rect.x < 1400:
            self.rect.x += self.speed
        if keys_pressed[K_SPACE]:
            self.shot()
        self.bullets.draw(window)
        self.bullets.update()
        if self.wait % 30 != 0:
            self.wait += 1
        rend_health = font.render(str(self.health), True, (34, 139, 34))
        rend_bullets = font.render(str(self.num_bullets), True, (150, 34, 34))
        window.blit(rend_health, (1200,10))
        window.blit(rend_bullets,(1400,10))






    



class Enemy(GameSprite):
    def update(self):
        if self.rect.y >= 1000:
            self.rect.y = -100
            self.rect.x = randint(0,1500)
            self.speed = randint(3,5)
            global num_l
            num_l += 1
        else:
            self.rect.y += self.speed


class Asteroid(GameSprite):
    def update(self):
        self.rect.y += self.speed
finish = True
gamer = Player(5, 700, 875, 'rocket.png', 100, 125)
monsters = sprite.Group()
asteroids = sprite.Group()
for i in range(7):
    monsters.add(Enemy(randint(1,4) , randint(0,1400), randint(-150, -50), 'ufo.png', 125, 100))
for i in range(2):
    asteroids.add(Asteroid(randint(1,4) , randint(0,1400), randint(-150, -50), 'asteroid.png', 125, 100))

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
    if finish:
        keys_pressed = key.get_pressed()
        window.blit(background, (0, 0))
        monsters.draw(window)
        monsters.update()
        gamer.reset()
        gamer.update()
        asteroids.draw(window)
        asteroids.update()
        if sprite.groupcollide(gamer.bullets, monsters, True, True):
            num_w += 1
            monsters.add(Enemy(randint(1,4) , randint(0,1400), randint(-150, -50), 'ufo.png', 125, 100))
        if num_l >= 5 or gamer.health == 0:
            rend_health = font.render(str(gamer.health), True, (34, 139, 34))
            window.blit(rend_health, (1200,10))
            window.blit(lose, (500, 500))
            finish = False
        elif num_w >= 10:
            window.blit(win, (500, 500))
            finish = False
        if sprite.spritecollide(gamer, monsters, True):
            gamer.health -= 1
            monsters.add(Enemy(randint(1,4) , randint(0,1400), randint(-150, -50), 'ufo.png', 125, 100))
        if sprite.spritecollide(gamer, asteroids, True): 
            gamer.health -= 1  
            asteroids.add(Asteroid(randint(1,4) , randint(0,1400), randint(-150, -50), 'asteroid.png', 125, 100))
        num_win = font.render('Счет:'+str(num_w), True, (255,255,255))
        num_lose = font.render('Пропущенно:'+str(num_l), True, (255,255,255))
        window.blit(num_lose, (100,200))
        window.blit(num_win,(100,100))
    clock.tick(FPS)
    display.update()


