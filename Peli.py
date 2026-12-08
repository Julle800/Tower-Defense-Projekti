import pygame
from objects.pelaaja import Pelaaja
from objects.vihollinen import Vihollinen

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
        self.vihollinen = Vihollinen(375, 0, 40, 1)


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
            self.vihollinen.päivitä(self.näyttö, self.pelaaja)

            #Jos vihollinen tulee areaRangelle
            if self.pelaaja.onko_kantamalla(self.vihollinen):
                print("Vihollinen tuli aluelle")
                print("Ammu")

            #Asetetaan fps ja flipataan näyttö jotta kaikki tulee näkyville
            pygame.display.flip()
            self.fps.tick(60)

        pygame.quit()


peli = Peli()
peli.main()
