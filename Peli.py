import pygame
from objects import pelaaja


#PÄÄSILMUKKA

class Peli:

    #ASETUKSET
    pygame.init()

    leveys = 800
    korkeus = 600
    näyttö = pygame.display.set_mode((leveys, korkeus))
    pygame.display.set_caption("TOWER DEFENSE")

    fps = pygame.time.Clock()

    päällä = True

    #Pelaaja
    pelaaja = pelaaja.Pelaaja(375, 300, 100, 50, "green")

    #SILMUKKA
    while päällä:

        #Jos klikkaa X niin peli sammuu
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                päällä = False

        #Näytön väri
        näyttö.fill("black")

        #RENDERAA PELI TÄHÄN
        
        #PelaajaTorni:
        pelaaja.piirrä(näyttö)
        #flippaa screeni jotta kaikki asiat ilmestyvät näytölle
        pygame.display.flip()

        fps.tick(60) #limitataaan fps 60

    pygame.quit()

