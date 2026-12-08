import pygame
import random
import math
from objects.pelaaja import Pelaaja
from objects.vihollinen import Vihollinen
from objects.ammus import Ammus
from systeemit.GUI import GUI

class Peli:
    def __init__(self):
        pygame.init()
        self.leveys = 800
        self.korkeus = 600
        self.näyttö = pygame.display.set_mode((self.leveys, self.korkeus))
        pygame.display.set_caption("TOWER DEFENSE")

        self.fps = pygame.time.Clock()
        self.päällä = True

        #Pelaaja
        self.pelaaja = Pelaaja(375, 275, 100, 50, "green", 250)

        #Viholliset
        self.viholliset = []
        self.luomisCD = 3000
        self.viimeluominen = 0

        #Ammus
        self.ammukset = []
        self.cooldown = 500 #millisekunteja 500 = 0.5
        self.viimelaukaus = 0

        #GUI
        self.gui = GUI(self.näyttö)

    #Luo vihollisen aina kun cooldown on menny
    def Luo_vihollinen(self):
        nyt = pygame.time.get_ticks()
        if nyt - self.viimeluominen >= self.luomisCD:
            kulma = random.uniform(0, 2 * math.pi)
            etäisyys = 500  # Tarpeeksi iso, jotta on aina 800x600 ruudun ulkopuolella

            x = self.pelaaja.rect.centerx + math.cos(kulma) * etäisyys
            y = self.pelaaja.rect.centery + math.sin(kulma) * etäisyys

            uusi_vihollinen = Vihollinen(x, y, 40, 1, 50)

            self.viholliset.append(uusi_vihollinen)
            self.viimeluominen = nyt


    def main(self):
        while self.päällä:

            #Kun painat X peli sammuu
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.päällä = False

            #taustaväri
            self.näyttö.fill("black")

            #Renderöidään peli tänne
            self.pelaaja.piirrä(self.näyttö)

            #Luodaan Vihollisia
            self.Luo_vihollinen()

            #Vihollisen päivitys ja ampuminen
            for vihollinen in self.viholliset[:]:
                vihollinen.päivitä(self.näyttö, self.pelaaja)

                if vihollinen.health <= 0:
                    self.viholliset.remove(vihollinen)
                    continue

                #Ampuminen kun vihollinen on kantamalla
                if self.pelaaja.onko_kantamalla(vihollinen):
                    nyt = pygame.time.get_ticks()
                    if nyt - self.viimelaukaus >= self.cooldown:
                        uusi_ammus = Ammus(
                            self.pelaaja.rect.centerx,
                            self.pelaaja.rect.centery,
                            vihollinen.rect.center,
                            10,  # koko
                            7,    # nopeus
                            25  #damage
                        )
                        self.ammukset.append(uusi_ammus)
                        self.viimelaukaus = nyt

                #Päivitetään kaikki ammukset ja tarkistetaan osumat
                for ammus in self.ammukset[:]:
                    ammus.päivitä(self.näyttö)

                    # Jos ammus osuu viholliseen poistetaan ammus ja damagen tekeminen
                    if ammus.rect.colliderect(vihollinen.rect):
                        print("Osuma!")
                        vihollinen.health -= uusi_ammus.damage

                        self.ammukset.remove(ammus)
                        print(vihollinen.health)

                    # Jos ammus lentää ruudun ulkopuolelle poistetaan ammus
                    elif not self.näyttö.get_rect().colliderect(ammus.rect):
                        self.ammukset.remove(ammus)

            #Piirretään GUI
            self.gui.piirrä()

            #Asetetaan fps ja flipataan näyttö jotta kaikki tulee näkyville
            pygame.display.flip()
            self.fps.tick(60)

        pygame.quit()


peli = Peli()
peli.main()
