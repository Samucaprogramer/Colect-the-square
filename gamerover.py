import pygame

pygame.init()

tela = pygame.display.set_mode((700, 600))
run = True
pygame.display.set_caption("Game Over")
meu_nome = pygame.image.load("/home/barreto/Área de Trabalho/Jogos/collect of the square/Feito por Samuel Moura.png")
Enzo = pygame.image.load("/home/barreto/Área de Trabalho/Jogos/collect of the square/New Piskel.png")
game_over = pygame.image.load("/home/barreto/Área de Trabalho/Jogos/collect of the square/Game Over.png")
fundo = pygame.image.load("/home/barreto/Área de Trabalho/Jogos/collect of the square/nebulaset.png")
pygame.mixer_music.load("/home/barreto/Área de Trabalho/Jogos/collect of the square/retro.wav")
pygame.mixer_music.play(-1)
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    tela.blit(fundo, (0, 0))
    tela.blit(game_over, (150, 100))
    tela.blit(meu_nome, (100, 400))
    tela.blit(Enzo, (400, 400))

    pygame.display.flip()

pygame.quit()
