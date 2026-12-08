import pygame

class Ammus:

    def __init__(self, x, y, kohde_pos, koko, nopeus, damage):
        self.pos = pygame.math.Vector2(x, y)
        self.x = x
        self.y = y
        self.koko = koko
        self.nopeus = nopeus
        self.damage = damage

        # Lasketaan suunta kohti vihollista ampumishetkellä
        suunta = pygame.math.Vector2(kohde_pos) - self.pos
        if suunta.length() > 0:
            self.suunta = suunta.normalize()
        else:
            self.suunta = pygame.math.Vector2(0, -1)

        # Ammuksen hitbox
        self.rect = pygame.Rect(x, y, self.koko, self.koko)
        self.rect.center = (round(self.pos.x), round(self.pos.y))

    # Päivittää ammuksen sijainnin
    def päivitä(self, näyttö):
        self.pos += self.suunta * self.nopeus
        self.rect.center = (round(self.pos.x), round(self.pos.y))
        self.piirrä(näyttö)


    #Piirtää ammuksen
    def piirrä(self, näyttö):
        pygame.draw.circle(näyttö, "blue", self.rect.center, self.koko // 2)