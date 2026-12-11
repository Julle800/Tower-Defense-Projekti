import pygame

class GameOver:
    def __init__(self, näyttö):
        self.näyttö = näyttö
        self.leveys = näyttö.get_width()

        #fontit
        self.iso = pygame.font.SysFont("arial", 60)
        self.pieni = pygame.font.SysFont("arial", 28)

        #nappien rectit ja paikka
        self.pelaa_nappi = pygame.Rect(0, 0, 180, 50)
        self.pelaa_nappi.center = (self.leveys // 2 - 110, 480)

        self.quit_nappi = pygame.Rect(0, 0, 180, 50)
        self.quit_nappi.center = (self.leveys // 2 + 110, 480)

    # Näyttää ruudun ja palauttaa "uusi" tai "lopeta"
    def näytä(self, pisteet, aika, uusi_pisteet, uusi_aika, paras_pisteet, paras_aika, fps):
        #jotta aika näkyy järkevämmin
        min_, sek = divmod(aika, 60)
        paras_min, paras_sek = divmod(paras_aika, 60)

        #Tekstit
        rivit = [
            (self.iso, "GAME OVER", "red"),
            (self.pieni, f"Pisteet: {pisteet}" + ("  UUSI ENNÄTYS!" if uusi_pisteet else ""), "black"),
            (self.pieni, f"Aika: {min_:02d}:{sek:02d} min" + ("  UUSI ENNÄTYS!" if uusi_aika else ""), "black"),
            (self.pieni, f"Paras: {paras_pisteet} pistettä / {paras_min:02d}:{paras_sek:02d} min", "black"),
        ]

        #Napin painallukset
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "lopeta"
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.pelaa_nappi.collidepoint(event.pos):
                        return "uusi"
                    if self.quit_nappi.collidepoint(event.pos):
                        return "lopeta"

            self.näyttö.fill("lightgray")

            y = 130
            for fontti, teksti, väri in rivit:
                kuva = fontti.render(teksti, True, väri)
                self.näyttö.blit(kuva, kuva.get_rect(center=(self.leveys // 2, y)))
                y += 60

            self.piirrä_nappi(self.pelaa_nappi, "Pelaa")
            self.piirrä_nappi(self.quit_nappi, "Lopeta")

            pygame.display.flip()
            fps.tick(30)

    #funktio nappejen piirtämiseen hover ja teema valmiina
    def piirrä_nappi(self, rect, teksti):
        if rect.collidepoint(pygame.mouse.get_pos()):
            väri = (90, 90, 90)
        else:
            väri = (50, 50, 50)

        pygame.draw.rect(self.näyttö, väri, rect, border_radius=8)
        pygame.draw.rect(self.näyttö, "white", rect, width=2, border_radius=8)

        kuva = self.pieni.render(teksti, True, "white")
        self.näyttö.blit(kuva, kuva.get_rect(center=rect.center))