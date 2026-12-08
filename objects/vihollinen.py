import pygame

class Vihollinen:

    def __init__(self, x, y, koko, nopeus):
        #Alusta parametrit
        self.x = x
        self.y = y
        self.koko = koko
        self.nopeus = nopeus

        #Vihollisen kuva muuta oikeaan kokoon
        self.vihollinen_kuva = pygame.image.load("Data/Enemy spaceships/Vihollinen.png").convert_alpha()
        self.vihollinen_kuva = pygame.transform.scale(self.vihollinen_kuva,(self.koko, self.koko))

        #Vihollisen rect
        self.vihollinen_rect = pygame.Rect(self.x, self.y, self.koko, self.koko)


    #Päivittää Vihollisen
    def päivitä(self, näyttö):
        self.y += self.nopeus

        self.vihollinen_rect.topleft = (self.x, self.y)

        self.piirrä(näyttö=näyttö)

    #Piirtää Vihollisen
    def piirrä(self, näyttö):
        näyttö.blit(self.vihollinen_kuva, (self.x, self.y))