import pygame

class Vihollinen:

    def __init__(self, x, y, koko, nopeus, health, vahinko=10):
        self.pos = pygame.math.Vector2(x, y)
        self.koko = koko
        self.nopeus = nopeus
        self.health = health
        self.vahinko = vahinko

        #Vihollisen rect
        self.rect = pygame.Rect(x, y, self.koko, self.koko)

        #attackspeed
        self.lyönti_viive = 1000
        self.viime_lyönti = 0

    #Päivittää Vihollisen

    def päivitä(self, näyttö, pelaaja):
        kohde = pygame.math.Vector2(pelaaja.rect.center)
        suunta = kohde - self.pos

        if suunta.length() > 0:
            suunta = suunta.normalize()

            #Tallennetaan vanha sijainti ennen liikkumista
            vanha_pos = self.pos.copy()

            #Liikutaan ja päivitetään rect heti tarkistusta varten
            self.pos += suunta * self.nopeus
            self.rect.center = (round(self.pos.x), round(self.pos.y))

            #Jos osuu pelaajaan perutaan liike ja tehdään vahinkoa
            if self.rect.colliderect(pelaaja.rect):
                self.pos = vanha_pos
                self.rect.center = (round(self.pos.x), round(self.pos.y))

                nyt = pygame.time.get_ticks()
                if nyt - self.viime_lyönti >= self.lyönti_viive:
                    pelaaja.playerhealth -= self.vahinko
                    self.viime_lyönti = nyt
                    print(f"Pelaajan HP: {pelaaja.playerhealth}")

        self.piirrä(näyttö)

    #Piirtää Vihollisen
    def piirrä(self, näyttö):

        #piirtää vihollisen
        pygame.draw.rect(näyttö, "red",(self.rect))

        #Piirtää hitboxin Vain testausta varten
        #pygame.draw.rect(näyttö, "green", self.rect, 2)