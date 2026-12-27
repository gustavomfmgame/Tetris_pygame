from sys import exit
from Mapa import paredesmapa
import pygame
from Peças import gerarpeca, mover_peca, colisao, acumuladorpecas, checar_rotacao, limparlinha, armazenarcoordcor, proximapeca

pygame.init()
Tela = pygame.display.set_mode((510,660))
clock = pygame.Clock()

font = pygame.font.Font(None, 36)

def gerar_proxpeca():
    exibirproxpeca = []
    auxproxpeca = proximapeca()
    for i in auxproxpeca:
        quadrado = pygame.Rect(i[0]*30, i[1]*30, 30, 30)
        exibirproxpeca.append(quadrado)

    for quadrado in exibirproxpeca:
        pygame.draw.rect(Tela, (255,0,0), quadrado)

def gerar_peca(casaspeca, cor):
    QuadradosPecas = []
    for i in casaspeca:
        quadrado = pygame.Rect(i[0]*30, i[1]*30, 30, 30)
        QuadradosPecas.append(quadrado)

    for quadrado in QuadradosPecas:
        pygame.draw.rect(Tela,cor,quadrado)

def gerar_peca_encaixada(coordscor):
    cores = []
    listapecasencaixadas = []
    coordspecas = list(coordscor)
    coordsencaixadas = coordspecas
    for i in coordsencaixadas:
        quadradoencaixado = pygame.Rect(i[0]*30,i[1]*30, 30, 30)
        if quadradoencaixado not in listapecasencaixadas:
            listapecasencaixadas.append(quadradoencaixado)

    for i in coordspecas:
        cor = coordscor[i]
        cores.append(cor)

    contadorcor = 0
    for quadradoencaixado in listapecasencaixadas:
        auxcor = cores[contadorcor]
        pygame.draw.rect(Tela,auxcor,quadradoencaixado)
        contadorcor+=1

def gerarmapa():
    for parede in paredesmapa:
        pygame.draw.rect(Tela,(0,0,200),parede)

def main ():
    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
        Tela.fill((30,30,30))
        casaspeca, cor = gerarpeca()
        possivelrodar = checar_rotacao()
        gerar_peca(casaspeca, cor)
        mover_peca(casaspeca, possivelrodar)
        colisao(casaspeca)
        pontuacao = limparlinha()
        pecasencaixadas = acumuladorpecas(casaspeca)
        coordscor = armazenarcoordcor(pecasencaixadas, cor)
        gerar_peca_encaixada(coordscor)
        gerar_proxpeca()
        gerarmapa()

        text_surface = font.render(f"Pontos: {pontuacao}", True, (255,255,255))
        text_rect = text_surface.get_rect(topleft=(120, 635))
        Tela.blit(text_surface, text_rect)

        pygame.display.update()
        clock.tick(60)

if __name__ == '__main__':
    main()
