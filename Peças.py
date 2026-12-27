import pygame
from Mapa import mapa
import random
from collections import deque

pontuacao = 0

memoriapeca = deque()
memoriapeca.append(0)

cores = [(255, 165, 0),(0, 0, 255),(255,0,0),(0,255,0),(128,0,128),(255,255,0),(0,255,255)]

coordspecas = {"O":[[(0,0),(0,1),(1,0),(1,1)]],
               
               "I":[[(0,0),(0,1),(0,2),(0,3)],
                    [(-2,2),(-1,2),(0,2),(1,2)]],

               "S":[[(0,0),(0,1),(1,1),(1,2)],
                    [(0,1),(1,1),(1,0),(2,0)]],

               "Z":[[(1,0),(1,1),(0,1),(0,2)],
                    [(0,0),(1,0),(1,1),(2,1)]],

               "L":[[(1,0),(1,1),(1,2),(2,2)],
                    [(0,0),(0,1),(1,0),(2,0)],
                    [(0,0),(1,0),(1,1),(1,2)],
                    [(0,2),(1,2),(2,2),(2,1)]],
                    
                "T":[[(2,1),(1,1),(1,2),(1,0)],
                     [(2,1),(1,1),(1,2),(0,1)],
                     [(1,0),(1,1),(1,2),(0,1)],
                     [(2,1),(1,1),(1,0),(0,1)]],
                     
                "J":[[(1,0),(1,1),(1,2),(0,2)],
                     [(0,1),(0,0),(1,1),(2,1)],
                     [(1,0),(0,0),(0,1),(0,2)],
                     [(0,1),(1,1),(2,1),(2,2)]]}

pecasencaixadas = []

class Peca:

    def __init__(self):
        self.x = 5
        self.y = 2
        self.rotacao = 0
        self.forma = 0
        self.delay = 0
        self.ativo = False
        self.cor = None

    def sortearpecas(self):
        if not self.ativo:
            memoriapeca.popleft()
            while len(memoriapeca)<2:
                forma = random.choice(list(coordspecas.values()))
                memoriapeca.append(forma)
            self.ativo = True
            return memoriapeca

    def queda(self):
        if self.ativo:
            if self.delay>=20:
                self.y+=1 
                self.delay=0
            self.delay+=1
            
peca=Peca()

def gerarpeca():
    global peca
    if not peca.ativo:
        peca = Peca()
        peca.cor = random.choice(cores)
        forma = peca.sortearpecas()
        peca.forma = forma[0]
        forma_atual = peca.forma[0]

    forma_atual = peca.forma[peca.rotacao]
    cor = peca.cor
    casaspeca = []
    for i in range(4):
        X = peca.x+forma_atual[i][0]
        Y = peca.y+forma_atual[i][1]
        casaspeca.append((X,Y))
    return casaspeca, cor

def proximapeca():
    auxproxpeca = []
    for i in range(4):
        x = 13+memoriapeca[1][0][i][0]
        y = 2+memoriapeca[1][0][i][1]
        auxproxpeca.append((x,y))
    return auxproxpeca



def checar_rotacao():
    possivelrodar = True
    auxcasaspeca = []
    auxforma_atual = 0
    if peca.rotacao+1 <= len(peca.forma)-1:
        auxforma_atual = peca.forma[peca.rotacao+1]
    X=0
    Y=0
    if auxforma_atual != 0:
        for i in range(4):
            X = peca.x+auxforma_atual[i][0]
            Y = peca.y+auxforma_atual[i][1]
            auxcasaspeca.append((X,Y))
        for i in auxcasaspeca:
            x,y = i
            if i in pecasencaixadas or mapa[y-1][x]=='#':
                possivelrodar = False
    
    return possivelrodar


mov_delay=0
rot_delay=0

def mover_peca(casaspeca, possivelrodar):
    global mov_delay, rot_delay
    verificacao = 0
    keys = pygame.key.get_pressed()
    if mov_delay>=3:
        if keys[pygame.K_r]: 
            if rot_delay >=10:
                if possivelrodar:
                    peca.rotacao+=1 
                    rot_delay=0
            if peca.rotacao >= len(peca.forma):
                peca.rotacao=0
        elif keys[pygame.K_d]: 
            for i in casaspeca:
                if (i[0]+1,i[1]) in pecasencaixadas or mapa[i[1]][i[0]+1] == '#':
                    break
                verificacao+=1
            if verificacao == 4:
                peca.x+=1
        elif keys[pygame.K_a]: 
            for i in casaspeca:
                if (i[0]-1,i[1]) in pecasencaixadas or mapa[i[1]][i[0]-1] == '#':
                    break
                verificacao+=1
            if verificacao == 4:
                peca.x-=1
        mov_delay=0
    mov_delay+=1
    rot_delay+=1
    peca.queda()


def colisao(casaspeca):
    for i in casaspeca:
        x=i[0]
        y=i[1]
        if y>=21:
            peca.ativo=False
            break
        if (x,y) in pecasencaixadas:
            peca.ativo=False
            break


def acumuladorpecas(casaspeca):
    global pecasencaixadas
    if not peca.ativo:
        for i in casaspeca:
            pecasencaixadas.append((i[0],i[1]-1))
    return pecasencaixadas

def limparlinha():
    global pontuacao
    for i in range(21):
        acumuladorindices = []
        pecaseliminadasdescida = []
        pecasquedescem = []
        contador = 0
        for par in pecasencaixadas:
            y = par[1]
            if i == y:
                acumuladorindices.append(par)
                contador+=1
        if contador == 10:
            pontuacao += 100
            j=0
            for j in acumuladorindices:
                pecasencaixadas.remove(j)
            for i in pecasencaixadas:
                if i[1] < j[1]:
                    pecaseliminadasdescida.append(i)
                    k = (i[0],i[1]+1)
                    pecasquedescem.append(k)
            for i in pecaseliminadasdescida:
                pecasencaixadas.remove(i)
            for i in pecasquedescem:
                pecasencaixadas.append(i)
    return pontuacao

coordscor = {}

def armazenarcoordcor(pecasencaixadas, cor):
    auxcoordsdeletadas = []
    for i in pecasencaixadas:
        if i not in coordscor:
            coordscor[i] = cor
    for i in coordscor:
        if i not in pecasencaixadas:
            auxcoordsdeletadas.append(i)
    for i in auxcoordsdeletadas:
        del coordscor[i]

    return coordscor


if __name__ == '__main__':
    gerarpeca()      
