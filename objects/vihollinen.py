import pygame

class Vihollinen:

    def __init__(self, x, y, koko, nopeus, health, vahinko=10):
        self.pos = pygame.math.Vector2(x, y)
        self.koko = koko
        self.nopeus = nopeus
        self.health = health
        self.vahinko = vahinko

        self.väri = "red"   #Käytä tätä värin laitossa
        self.flash_loppu = 0

        #Vihollisen rect
        self.rect = pygame.Rect(x, y, self.koko, self.koko)

        #attackspeed
        self.lyönti_viive = 1000
        self.viime_lyönti = 0


    #Funktio vihollisen dmg välähdykseen
    def flash(self, nyt, kesto=100):
        self.flash_loppu = nyt + kesto


    #Päivittää Vihollisen

    def päivitä(self, näyttö, pelaaja, nyt):
        self.väri = "white" if nyt < self.flash_loppu else "red" #DMG FLASH
        kohde = pygame.math.Vector2(pelaaja.rect.center)
        suunta = kohde - self.pos

        if suunta.length() > 0:
            suunta = suunta.normalize()
            vanha_pos = self.pos.copy()

            self.pos += suunta * self.nopeus
            self.rect.center = (round(self.pos.x), round(self.pos.y))

            if self.rect.colliderect(pelaaja.rect):
                self.pos = vanha_pos
                self.rect.center = (round(self.pos.x), round(self.pos.y))

                if nyt - self.viime_lyönti >= self.lyönti_viive:
                    pelaaja.playerhealth -= self.vahinko
                    self.viime_lyönti = nyt

            self.piirrä(näyttö)

    #Piirtää Vihollisen
    def piirrä(self, näyttö):

        #piirtää vihollisen
        pygame.draw.rect(näyttö, self.väri,(self.rect))

        #Piirtää hitboxin Vain testausta varten
        #pygame.draw.rect(näyttö, "green", self.rect, 2)