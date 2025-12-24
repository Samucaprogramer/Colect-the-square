import pygame
import random

pygame.init()
screen = pygame.display.set_mode((700, 600))
pygame.display.set_caption("Collect of the Square")
clock = pygame.time.Clock()
running = True
dt = 0
tamanho_da_bolinha = 10
player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
bola_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 3)
pygame.mixer_music.load("/home/barreto/Área de Trabalho/Jogos/collect of the square/Hero Immortal.mp3")
pygame.mixer_music.play(-1)
numaroaleatorio_x = random.randint(0, 500)
Enzo = pygame.image.load("/home/barreto/Área de Trabalho/Jogos/collect of the square/New Piskel.png")
numaroaleatorio_y = random.randint(0, 400)
fundo = pygame.image.load("/home/barreto/Área de Trabalho/Jogos/collect of the square/nebulaset.png")
back = pygame.transform.scale(fundo, (700, 600))
x = 0
y = 0
n_x = 1
n_y = 1
x_2 = 0
y_2 = 0
y_3 = 0
n_x_2 = -1
n_y_2 = -1
x_3 = 0
points = 0
meu_nome = pygame.image.load("/home/barreto/Área de Trabalho/Jogos/collect of the square/Feito por Samuel Moura.png")
Enzo = pygame.image.load("/home/barreto/Área de Trabalho/Jogos/collect of the square/New Piskel.png")
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.blit(back, (0, 0))
    screen.blit(Enzo, (20, 20))
    screen.blit(meu_nome, (580, 460))
    bolinha = pygame.draw.circle(screen, "red", player_pos, tamanho_da_bolinha)
    quadrado = pygame.draw.rect(screen, [0, 0, 255], [numaroaleatorio_x, numaroaleatorio_x, 10, 10])
    enemy = pygame.draw.ellipse(screen, "green", [x, y, 50, 50])
    enemy_2 = pygame.draw.ellipse(screen, "white", [x_2, 255, 50, 50])

    if x > 900:
        x = 0
    x = x + n_x
    if y > 600:
        y = 0
    y = y + n_y
    if x_2 > 900:
        x_2 = 0
    x_2 = x + n_x
    if player_pos.x >= 700:
        player_pos.x = 700
    if player_pos.x <= 0:
        player_pos.x = 0
    if player_pos.y >= 600:
        player_pos.y = 600
    if player_pos.y <= 0:
        player_pos.y = 0

    if bolinha.colliderect(quadrado):
        tamanho_da_bolinha += 1
        numaroaleatorio_x = random.randint(0, 400)
        numaroaleatorio_y = random.randint(0, 300)
        n_x += 0.5
        n_y += 0.5
        x_2 = x + 0.5
    if bolinha.colliderect(enemy):
        tamanho_da_bolinha -= 1
    if bolinha.colliderect(enemy_2):
        tamanho_da_bolinha -= 1
    if tamanho_da_bolinha < 1:
        pygame.quit()
        from gamerover import tela

    elif tamanho_da_bolinha > 70:
        pygame.quit()
        print('You Win')

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        player_pos.y -= 300 * dt
    if keys[pygame.K_DOWN]:
        player_pos.y += 300 * dt
    if keys[pygame.K_LEFT]:
        player_pos.x -= 300 * dt
    if keys[pygame.K_RIGHT]:
        player_pos.x += 300 * dt


    pygame.display.flip()



    dt = clock.tick(60) / 1000

pygame.quit()
