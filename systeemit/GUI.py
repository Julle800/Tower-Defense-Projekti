import pygame

class GUI:

    def __init__(self, näyttö, pelaaja):
        self.näyttö = näyttö
        self.pelaaja = pelaaja
        self.fontti = pygame.font.SysFont("Arial", 20)

        self.valikko_auki = False

        #Upgrade GUI:n valikko rectit
        self.valikko_box = pygame.Rect(0, 0, 200, 550)
        self.valikko_box.center = (680, 300)   # Mihin boxi menee


    #funktio joka käsittelee miten päivitys boxi avautuu
    def käsittele_tapahtuma(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1: #jos klikkaat hiiren vasemmalla
            if self.pelaaja.rect.collidepoint(event.pos):   #jos klikkaat pelaajaa
                self.valikko_auki = not self.valikko_auki
                #print("Valikko auki:", self.valikko_auki)

    #piirtää upgrade valikon
    def piirrä_valikko(self):
        pygame.draw.rect(self.näyttö, (40, 40, 40), self.valikko_box, border_radius=12)
        pygame.draw.rect(self.näyttö, "white", self.valikko_box, width=3, border_radius=12)

        otsikko = self.fontti.render("Päivitykset", True, "white")
        self.näyttö.blit(otsikko, otsikko.get_rect(midtop=(self.valikko_box.centerx, self.valikko_box.top + 15)))

    def piirrä(self):

        #Piirrä upgrade GUI jos valikko on auki
        if self.valikko_auki:
            self.piirrä_valikko()