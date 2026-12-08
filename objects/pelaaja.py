import pygame

#Pelaaja olio
class Pelaaja:

    def __init__(self, x, y, playerhealth, koko, väri): #Mitä pelaaja tuo mukanaan
        self.x = x
        self.y = y
        self.playerhealth = playerhealth
        self.koko = koko
        self.väri = väri


    def piirrä(self, näyttö):   #funktio joka piirtää pelaajan näytölle

        pygame.draw.rect(näyttö, self.väri, (self.x, self.y, self.koko, self.koko))