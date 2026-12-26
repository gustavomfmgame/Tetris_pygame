from sys import exit
from Mapa import paredesmapa
import pygame
from Peças import gerarpeca, mover_peca, colisao, acumuladorpecas, checar_rotacao, limparlinha

pygame.init()
Tela = pygame.display.set_mode((360,660))
clock = pygame.Clock()

def gerar_peca(casaspeca):
    QuadradosPecas = []
    for i in casaspeca:
        quadrado = pygame.Rect(i[0]*30, i[1]*30, 30, 30)
        QuadradosPecas.append(quadrado)

    for quadrado in QuadradosPecas:
        pygame.draw.rect(Tela,(255,0,0),quadrado)

def gerar_peca_encaixada(pecasencaixadas):
    listapecasencaixadas = []
    coordsencaixadas = pecasencaixadas
    for i in coordsencaixadas:
        quadradoencaixado = pygame.Rect(i[0]*30,i[1]*30, 30, 30)
        if quadradoencaixado not in listapecasencaixadas:
            listapecasencaixadas.append(quadradoencaixado)

    for quadradoencaixado in listapecasencaixadas:
        pygame.draw.rect(Tela,(0,255,0),quadradoencaixado)

def gerarmapa():
    for parede in paredesmapa:
        pygame.draw.rect(Tela,(0,0,255),parede)

def main ():
    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
        Tela.fill((30,30,30))
        casaspeca = gerarpeca()
        possivelrodar = checar_rotacao()
        gerar_peca(casaspeca)
        mover_peca(casaspeca, possivelrodar)
        colisao(casaspeca)
        pecasencaixadas = acumuladorpecas(casaspeca)
        gerar_peca_encaixada(pecasencaixadas)
        limparlinha()
        gerarmapa()


        pygame.display.update()
        clock.tick(60)

if __name__ == '__main__':
    main()