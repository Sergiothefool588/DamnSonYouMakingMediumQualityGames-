#Create your own shooter
from random import randint
from pygame import *
from pygame import sprite, image, transform
mixer.init()
mixer.music.load('space.ogg')
mixer.music.set_volume(0.1)
mixer.music.play()
fire_sound = mixer.Sound('veryepichitsound.mp3')
fire_sound.set_volume(0.2)
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_X, player_y, size_x, size_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_X
        self.rect.y = player_y




    
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
class Explosion(sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = transform.scale(image.load("wompwompgoanddealwithit2.png"), (80, 80))
        self.rect = self.image.get_rect(center=(x, y))
        self.timer = 30  # frame durasi ledakan

    def update(self):
        self.timer -= 1
        if self.timer <= 0:
            self.kill()  # hilang setelah selesai
class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys [K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed

        
    def fire(self):
        bullet = Bullet ('cannonball.png', self.rect.centerx, self.rect.top, 50, 30 , -15)
        bullets.add(bullet)
class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost 
        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = 0
            lost = lost + 1
class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()
class BossEnemy(GameSprite):
    def __init__(self, img, x, y, w, h, speed, hp, reward):
        super().__init__(img, x, y, w, h, speed)
        self.hp = hp
        self.reward = reward
    def update(self):
        self.rect.y += self.speed
        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = randint(-200, -80)
    def hit(self):
        self.hp -= 1
        if self.hp <= 0:
            self.kill()
            return self.reward
        return 0
banner_timer = 0
banner_text = ""
mothership_spawned = False
future_spawned = False
bullets = sprite.Group()
score = 0
lost = 0
win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption("'Napoleon the aliens are invading, what should we do.'")
background = transform.scale(image.load("thebattlefieldofnapoleonvsaliensthatfoundoutabouttimetravel.jpg"), (win_width, win_height))
game = True
clock = time.Clock()
FPS = 60
ship = Player('anawkwardcannonfromnapoleonpointingupwards.png', 5, win_height - 100, 200, 100, 10)
monsters = sprite.Group()
for i in range(1, 6):
    monster = Enemy('ufo.png', randint(80, win_width - 80), -40, 80, 30, randint(1, 5))
    monsters.add(monster)
font.init()
font2 = font.Font(None, 36)  
finish = False
max_lost = 30
font.init()
font1 = font.Font(None, 80)
win = font1.render('YOU WIN!', True, (255, 255, 255))
lose = font1.render('YOU LOSE!', True, (180, 0, 0))
bosses = sprite.Group()
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                fire_sound.play()
                ship.fire()
    if  not finish:
        window.blit(background,(0, 0))
        text = font2.render("Score:" + str(score), 1, (255, 255, 255))
        window.blit(text, (10, 20))
        text_lose = font2.render("Missed:" + str(lost), 1, (255, 255, 255))
        window.blit(text_lose, (10, 50))
        bullets.update()
        bullets.draw(window)
        monsters.update()
        monsters.draw(window)
        bosses.update()
        bosses.draw(window)
        ship.update()
        ship.reset()
        if (score == 50  and not mothership_spawned) or (score == 195  and not mothership_spawned):
            mship = BossEnemy("hellomothership.png", randint(80, win_width-160), -120, 150, 250, randint(1,2), hp=15, reward = 30  )
            bosses.add(mship)
            mothership_spawned = True
            banner_text = "Boss1 incoming (HP 10)"
            banner_timer= 120
        if score == 100:
            mothership_spawned = False
        if (score == 100 and not future_spawned) or (score == 194 and not future_spawned) or (score == 230 and not future_spawned):
            fship = BossEnemy("future ufo.png", randint(80, win_width-160), -120, 120, 80, randint(1,1), hp=25, reward = 60)
            bosses.add(fship)
            future_spawned = True
            banner_text = "Boss2 incoming (HP 20)"
            banner_timer= 120
        collides = sprite.groupcollide(monsters, bullets, True, True)
        for c in collides:
            score += 1
            monster = Enemy('ufo.png', randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
            monsters.add(monster)
        for b in list(bosses):
            hits_boss = sprite.spritecollide(b, bullets, True)
            for _ in hits_boss:
                got = b.hit()
                if got > 0:
                    score += got
        #if pygame.sprite.collide_rect(Player,bosses):
           # explosion = Explosion(bosses.rect.centerx, bosses.rect.centery)
        if sprite.spritecollide(ship, monsters, True):
            score -= 2
            monster = Enemy('ufo.png', randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
            monsters.add(monster)     
        if score < -5 or lost > 35:
            finish=True
            window.blit(lose, (200, 200))
        if score >= 350:
            easy_win_text = font1.render('EASY WIN!', True, (0, 255, 0))
            window.blit(easy_win_text, (200, 200))
            display.update()
            time.delay(2000 )   
        display.update()
        clock.tick(FPS)