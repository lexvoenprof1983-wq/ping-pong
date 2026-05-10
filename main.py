from pygame import *
from random import randint
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_y, player_x, player_speed, size):
        super().__init__()
        self.image = transform.scale(image.load(player_image), size)
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.y = player_y
        self.rect.x = player_x
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
class Player(GameSprite):
    def update_l(self):
        keys = key.get_pressed()
        if keys[K_s] and self.rect.y < 500 - self.rect.height - 5:
            self.rect.y += self.speed
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
    def update_r(self):
        keys = key.get_pressed()
        if keys[K_DOWN] and self.rect.y < 500 - self.rect.height - 5:
            self.rect.y += self.speed
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed


window = display.set_mode((700, 500))
display.set_caption('Пинг-Понг')

clock = time.Clock()
FPS = 60
run = True
finish = False

racket_left = Player("racket.png", 200, 30, 5, (50, 150))
racket_right = Player("racket.png", 200, 620, 5, (50, 150))
ball = GameSprite('tenis_ball.png',225,325,0,(50,50))
font.init()
my_font = font.SysFont("Arial", 35)
win = my_font.render("Вы победили!", True, (255, 255, 0))
speed_x, speed_y = 3,3
while run:
    for e  in event.get():
        if e.type == QUIT:
            run = False
    window.fill((70, 107, 81))
    if not finish:
        racket_left.update_l()
        racket_right.update_r()
        racket_left.reset()
        racket_right.reset()
        ball.reset()
        ball.rect.x += speed_x
        ball.rect.y += speed_y
        if ball.rect.y > 500 - ball.rect.height or ball.rect.y < 0 :
            speed_y *= -1
        if sprite.collide_rect(racket_right,ball) or sprite.collide_rect(racket_left, ball):
            speed_x *= -1
    display.update() 
    clock.tick(60)
