import pygame


pygame.init()

paredesmapa = []

colunas = 12
linhas = 22

mapa = [[' ' for i in range(colunas)]for j in range (linhas)]

for i in range(linhas):
    mapa[i][0] = '#'
    mapa[i][-1] = '#'

for j in range(colunas):
    mapa[0][j] = "#"
    mapa[-1][j] = "#"

for i, linha in enumerate (mapa):
    for j, caractere in enumerate(linha):
        if caractere == '#':
            parede = pygame.Rect(j*30, i*30, 30, 30)
            paredesmapa.append(parede)


if __name__=='__main__':
 pass