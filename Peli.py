import pygame
import random
import math

from objects.pelaaja import Pelaaja
from objects.vihollinen import Vihollinen
from objects.ammus import Ammus

from systeemit.GUI import GUI
from systeemit.scoreJAaika import scoreJAaika
from systeemit.tietokanta import Tietokanta


class Peli:
    def __init__(self):
        pygame.init()
        self.leveys = 800
        self.korkeus = 600
        self.näyttö = pygame.display.set_mode((self.leveys, self.korkeus))
        pygame.display.set_caption("TOWER DEFENSE")

        self.fps = pygame.time.Clock()
        self.päällä = True

        # Pelaaja
        self.pelaaja = Pelaaja(375, 275, 100, 50, "green", 250)

        # Viholliset
        self.viholliset = []
        self.luomisCD = 3000
        self.viimeluominen = 0

        # Ammus
        self.ammukset = []
        self.cooldown = 500  # millisekunteja 500 = 0.5
        self.viimelaukaus = 0

        # Pisteet ja aika
        self.score = scoreJAaika()

        self.päivitä_vaikeus()

        # Tietokanta
        self.tietokanta = Tietokanta()

        # GUI
        self.gui = GUI(self.näyttö, self.pelaaja)

    # Luo vihollisen aina kun cooldown on menny
    def Luo_vihollinen(self):
        nyt = pygame.time.get_ticks()
        if nyt - self.viimeluominen >= self.luomisCD:

            for _ in range(self.luomis_määrä):
                kulma = random.uniform(0, 2 * math.pi)
                etäisyys = 500

                x = self.pelaaja.rect.centerx + math.cos(kulma) * etäisyys
                y = self.pelaaja.rect.centery + math.sin(kulma) * etäisyys

                uusi_vihollinen = Vihollinen(
                    x, y, 40,
                    self.vihollis_nopeus,
                    self.vihollis_health,
                    self.vihollis_vahinko
                )
                self.viholliset.append(uusi_vihollinen)

            self.viimeluominen = nyt  # vain kerran

    #Tekee vihollisista vaikeampia
    def päivitä_vaikeus(self):
        self.taso = self.score.aika_sekunteina() // 30  #Aina kun 30sekuntia mennyt vihollinen vaikeentuu

        self.luomisCD = max(1000, 3000 * 0.9 ** self.taso)  #aloitus 3000 minimi 1000
        self.luomis_määrä = min(4, 1 + self.taso // 3)  #aloitus 1 maximi 4
        self.vihollis_health = min(200, 50 + self.taso * 10) #aloitus 50 maximi 200
        self.vihollis_nopeus = min(2.5, 1 + self.taso * 0.1)    #aloitus 1 maximi 2.5
        self.vihollis_vahinko = min(25, 10 + self.taso) #aloitus 10 maximi 25

    # Game over: tallennetaan tulos, näytetään ennätykset ja odotetaan näppäintä
    def game_over(self):
        pisteet = self.score.pisteet
        aika = self.score.aika_sekunteina()

        # Tarkistetaan ennätykset ENNEN tallennusta
        uusi_pisteet = pisteet > self.tietokanta.paras_pisteet()
        uusi_aika = aika > self.tietokanta.paras_aika()
        self.tietokanta.tallenna_tulos(pisteet, aika)

        iso = pygame.font.SysFont("arial", 60)
        pieni = pygame.font.SysFont("arial", 28)

        #GUI osuus
        rivit = [
            (iso, "GAME OVER", "red"),
            (pieni, f"Pisteet: {pisteet}" + ("  UUSI ENNÄTYS!" if uusi_pisteet else ""), "black"),
            (pieni, f"Aika: {aika} s" + ("  UUSI ENNÄTYS!" if uusi_aika else ""), "black"),
            (pieni, f"Paras: {self.tietokanta.paras_pisteet()} pistettä / {self.tietokanta.paras_aika()} s", "black"),
            (pieni, "Paina mitä tahansa näppäintä lopettaaksesi", "gray30"),
        ]

        odottaa = True
        while odottaa:
            for event in pygame.event.get():
                if event.type in (pygame.QUIT, pygame.KEYDOWN):
                    odottaa = False

            self.näyttö.fill("lightgray")
            y = 150
            for fontti, teksti, väri in rivit:
                kuva = fontti.render(teksti, True, väri)
                self.näyttö.blit(kuva, kuva.get_rect(center=(self.leveys // 2, y)))
                y += 60
            pygame.display.flip()
            self.fps.tick(30)

        self.päällä = False

    def main(self):
        while self.päällä:

            # Kun painat X peli sammuu
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.päällä = False
                self.gui.käsittele_tapahtuma(event)

            # Jos pelaajan hp loppuu peli päättyy
            if self.pelaaja.playerhealth <= 0:
                self.game_over()
                break

            # taustaväri
            self.näyttö.fill("lightgray")

            # Renderöidään peli tänne
            self.pelaaja.piirrä(self.näyttö)

            # Luodaan Vihollisia
            self.päivitä_vaikeus()
            self.Luo_vihollinen()

            # Vihollisten päivitys ja ampuminen
            for vihollinen in self.viholliset:
                vihollinen.päivitä(self.näyttö, self.pelaaja)

                # Ampuminen kun vihollinen on kantamalla
                if self.pelaaja.onko_kantamalla(vihollinen):
                    nyt = pygame.time.get_ticks()
                    if nyt - self.viimelaukaus >= self.cooldown:
                        uusi_ammus = Ammus(
                            self.pelaaja.rect.centerx,
                            self.pelaaja.rect.centery,
                            vihollinen.rect.center,
                            10,  # koko
                            7,   # nopeus
                            25   # damage
                        )
                        self.ammukset.append(uusi_ammus)
                        self.viimelaukaus = nyt

            # Päivitetään kaikki ammukset kerran per frame ja tarkistetaan osumat
            for ammus in self.ammukset[:]:
                ammus.päivitä(self.näyttö)

                osui = False
                for vihollinen in self.viholliset:
                    if ammus.rect.colliderect(vihollinen.rect):
                        vihollinen.health -= ammus.damage
                        osui = True
                        break

                # Poistetaan ammus jos se osui tai lensi ruudun ulkopuolelle
                if osui or not self.näyttö.get_rect().colliderect(ammus.rect):
                    self.ammukset.remove(ammus)

            # Poistetaan kuolleet viholliset ja annetaan pisteet
            for vihollinen in self.viholliset[:]:
                if vihollinen.health <= 0:
                    self.viholliset.remove(vihollinen)
                    self.score.lisää_pisteitä(1)

            # Piirretään score ja aika
            self.score.piirrä(self.näyttö)

            # Piirretään GUI
            self.gui.piirrä()

            # Asetetaan fps ja flipataan näyttö jotta kaikki tulee näkyville
            pygame.display.flip()
            self.fps.tick(60)

        self.tietokanta.sulje()
        pygame.quit()


peli = Peli()
peli.main()