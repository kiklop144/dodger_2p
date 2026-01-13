#inicialize pygame
import pygame as py
py.init()
#vytvoření okna
width, height = 800, 600
screen = py.display.set_mode((width, height))
py.display.set_caption("2 player dodger")
#nastavení
fps = 60
clock = py.time.Clock()
#obrázky
player_img = py.image.load("images/smiley.png")
player_rect = player_img.get_rect()
player_rect.center = (100, height // 2)
#meč
sword_img = py.image.load("images/sword.png")
sword_img = py.transform.rotate(sword_img, 135)
sword_rect = sword_img.get_rect()
sword_visible = False
#hlavní smyčka
running = True
while running:
    for event in py.event.get():
        if event.type == py.QUIT:
            running = False
        if event.type == py.MOUSEBUTTONDOWN:
            if event.button == 1:  # levé tlačítko myši
                sword_visible = not sword_visible
    
    mouse_keys = py.mouse.get_pressed()
    keys = py.key.get_pressed()
    #ovládání hráče
    if keys[py.K_w] and player_rect.top > 0:
        player_rect.y -= 3
    if keys[py.K_s] and player_rect.bottom < height:
        player_rect.y += 3
    #refresh obrazovky
    screen.fill((0, 0, 0))
    #vykreslení meče
    if sword_visible:
        screen.blit(sword_img, (player_rect.right, player_rect.centery - sword_rect.height // 2))
    #vykreslení hráče   
    screen.blit(player_img, player_rect)
    py.display.flip()
    #nastavení fps
    clock.tick(fps)
#ukončení pygame
print(player_img)
print(player_rect)
print(sword_img)
print(sword_rect)
py.quit()