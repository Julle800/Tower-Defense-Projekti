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
        self.pelaaja = Pelaaja(375, 275, 100, 50, "black", 250)

        # Viholliset
        self.viholliset = []
        self.luomisCD = 3000
        self.viimeluominen = 0

        # Ammus
        self.ammukset = []
        self.cooldown = 500  # millisekunteja 500 = 0.5
        self.viimelaukaus = 0
        self.ammus_damage = 25

        # Pisteet ja aika
        self.score = scoreJAaika()
        self.DT = 1000 / 60      # yhden päivitysaskeleen pituus millisekunteina
        self.pelin_aika = 0      # pelin oma kello

        self.päivitä_vaikeus()

        # Tietokanta
        self.tietokanta = Tietokanta()

        # GUI
        self.gui = GUI(self.näyttö, self.pelaaja)

    # Luo vihollisen aina kun cooldown on menny
    def Luo_vihollinen(self):
        nyt = self.pelin_aika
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
        self.taso = self.score.aika_sekunteina() // 60  #Aina kun jokin määrä sekuntia mennyt vihollinen vaikeentuu

        self.luomisCD = max(500, 3000 * 0.9 ** self.taso)  #aloitus 3000 minimi 1000
        self.luomis_määrä = min(6, 1 + self.taso // 3)  #aloitus 1 maximi 6
        self.vihollis_health = min(200, 50 + self.taso * 10) #aloitus 50 maximi 200
        self.vihollis_nopeus = min(2.5, 1 + self.taso * 0.1)    #aloitus 1 maximi 2.5
        self.vihollis_vahinko = min(25, 10 + self.taso) #aloitus 10 maximi 25


    #Funktio päivitysten ostamiseen
    def osta_päivitys(self, p):
        if p["taso"] >= p["max_taso"]:
            return
        if not self.score.kuluta(p["hinta"]):
            return

        p["taso"] += 1
        p["hinta"] = int(p["hinta"] * 1.25) + 1

        if p["nimi"] == "Damage":
            self.ammus_damage += 30
        elif p["nimi"] == "Firerate":
            self.cooldown = max(10, self.cooldown * 0.88)
        elif p["nimi"] == "Range":
            self.pelaaja.areaRange += 40
        elif p["nimi"] == "Health":
            self.pelaaja.playerhealth += 40
            self.pelaaja.max_health += 40
        elif p["nimi"] == "Regeneration":
            self.pelaaja.regenrate += 5

    # Game over: tallennetaan tulos, näytetään ennätykset ja odotetaan näppäintä
    def game_over(self):
        pisteet = self.score.pisteet_yhteensä
        aika = self.score.aika_sekunteina()

        # Tarkistetaan ennätykset ENNEN tallennusta
        uusi_pisteet = pisteet > self.tietokanta.paras_pisteet()
        uusi_aika = aika > self.tietokanta.paras_aika()
        self.tietokanta.tallenna_tulos(pisteet, aika)

        iso_fontti = pygame.font.SysFont("arial", 60)
        pieni_fontti = pygame.font.SysFont("arial", 28)

        rivit = [
            (iso_fontti, "GAME OVER", "red"),
            (pieni_fontti, f"Pisteet: {pisteet}" + ("  UUSI ENNÄTYS!" if uusi_pisteet else ""), "black"),
            (pieni_fontti, f"Aika: {aika} s" + ("  UUSI ENNÄTYS!" if uusi_aika else ""), "black"),
            (pieni_fontti, f"Paras: {self.tietokanta.paras_pisteet()} pistettä / {self.tietokanta.paras_aika()} s", "black"),
            (pieni_fontti, "Paina mitä tahansa näppäintä lopettaaksesi", "gray30"),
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

    #Kaikki peliin liikkuva logiikka
    def päivitä_peli(self):
        #päivitä aika, score ja regen
        self.pelin_aika += self.DT
        self.score.päivitä(self.DT)
        self.pelaaja.päivitä_regen(self.DT / 1000)

        #vaikeus ja vihollisen luonti
        self.päivitä_vaikeus()
        self.Luo_vihollinen()

        #ampuminen
        for vihollinen in self.viholliset:
            vihollinen.päivitä(self.näyttö, self.pelaaja, self.pelin_aika)

            if self.pelaaja.onko_kantamalla(vihollinen):
                if self.pelin_aika - self.viimelaukaus >= self.cooldown:
                    self.ammukset.append(Ammus(
                        self.pelaaja.rect.centerx,
                        self.pelaaja.rect.centery,
                        vihollinen.rect.center,
                        10, 7, self.ammus_damage
                    ))
                    self.viimelaukaus = self.pelin_aika

        for ammus in self.ammukset[:]:
            ammus.päivitä()

            osui = False
            for vihollinen in self.viholliset:
                if ammus.rect.colliderect(vihollinen.rect):
                    vihollinen.health -= ammus.damage
                    osui = True
                    break

            if osui or not self.näyttö.get_rect().colliderect(ammus.rect):
                self.ammukset.remove(ammus)

        #vihollisen kuolema ja pisteiden saanti
        for vihollinen in self.viholliset[:]:
            if vihollinen.health <= 0:
                self.viholliset.remove(vihollinen)
                self.score.lisää_pisteitä(3)

    #Oma funktio kaiken piirtämiseen
    def piirrä_peli(self):
        self.näyttö.fill("lightgray")
        self.pelaaja.piirrä(self.näyttö)
        for vihollinen in self.viholliset:
            vihollinen.piirrä(self.näyttö)
        for ammus in self.ammukset:
            ammus.piirrä(self.näyttö)
        self.score.piirrä(self.näyttö)
        self.gui.piirrä(self.score.pisteet)

    #Ajaa pelin
    def main(self):
        while self.päällä:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.päällä = False
                ostettu = self.gui.käsittele_tapahtuma(event)
                if ostettu:
                    self.osta_päivitys(ostettu)

            if self.pelaaja.playerhealth <= 0:
                self.game_over()
                break

            # Pelilogiikka ajetaan nopeuden verran kertoja per frame
            for _ in range(self.gui.nopeus):
                self.päivitä_peli()
                if self.pelaaja.playerhealth <= 0:
                    break

            self.piirrä_peli()

            pygame.display.flip()
            self.fps.tick(60)

        self.tietokanta.sulje()
        pygame.quit()


peli = Peli()
peli.main()