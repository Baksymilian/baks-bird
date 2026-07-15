import sys
import pygame
import random

pygame.init()
SZEROKOSC = 400
WYSOKOSC = 600
ekran = pygame.display.set_mode((SZEROKOSC, WYSOKOSC))
pygame.display.set_caption("Baks Bird")

zegar = pygame.time.Clock()

class Ptak:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.predkosc = 0
        self.grawitacja = 0.5
        self.sila_skoku = -8
    def rysuj(self, ekran):
        pygame.draw.circle(ekran, (255, 255, 0), (self.x, self.y), 15)
    def aktualizuj(self):
        self.predkosc = self.predkosc + self.grawitacja
        self.y = self.y + self.predkosc
    def skacz(self):
        self.predkosc = self.sila_skoku
class Rura:
    def __init__(self, x):
        self.x = x
        self.szerokosc = 60
        self.szczelina = 150
        self.predkosc = 3
        self.wysokosc_gora = random.randint(50, 350)
        self.y_dol = self.wysokosc_gora + self.szczelina
    def aktualizuj(self):
        self.x = self.x - self.predkosc
    def rysuj(self, ekran):
        pygame.draw.rect(ekran, (200, 200, 200), (self.x, 0, self.szerokosc, self.wysokosc_gora))
        pygame.draw.rect(ekran, (200, 200, 200), (self.x, self.y_dol, self.szerokosc, WYSOKOSC - self.y_dol))

        
        
ptak = Ptak(100, 300)
rury = []
while True:
    for zdarzenie in pygame.event.get():
        if zdarzenie.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if zdarzenie.type == pygame.KEYDOWN:
            if zdarzenie.key == pygame.K_SPACE:
                ptak.skacz()

    ekran.fill((135, 206, 235))
    ptak.aktualizuj()
    ptak.rysuj(ekran)
    if len(rury) == 0 or rury[-1].x < 200:
        rury.append(Rura(400))
    for r in rury:
        r.aktualizuj()
        r.rysuj(ekran)
    if rury[0].x < -60:
        rury.pop(0)
    pygame.display.flip()
    zegar.tick(60)
    

