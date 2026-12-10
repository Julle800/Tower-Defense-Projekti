import pygame

class GUI:

    def __init__(self, näyttö, pelaaja):
        self.näyttö = näyttö
        self.pelaaja = pelaaja
        self.fontti = pygame.font.SysFont("Arial", 20)
        self.pieni_fontti = pygame.font.SysFont("Arial", 18)

        self.valikko_auki = False

        #Upgrade GUI:n valikko rectit
        self.valikko_box = pygame.Rect(0, 0, 200, 550)
        self.valikko_box.center = (680, 300)   # Mihin boxi menee


        #Päivitykset samalla tavalla uusia
        self.päivitykset = [
            {"nimi": "Damage",   "taso": 0, "max_taso": 10, "hinta": 5},
            {"nimi": "Firerate",   "taso": 0, "max_taso": 10, "hinta": 5},
            {"nimi": "Range",    "taso": 0, "max_taso": 3, "hinta": 15},
            {"nimi": "Health",   "taso": 0, "max_taso": 10, "hinta": 5},
        ]

        #Tekee jokaselle päivitykselle oman napin käyttäen looppia
        for i, p in enumerate(self.päivitykset):
            p["rect"] = pygame.Rect(
                self.valikko_box.left + 15,
                self.valikko_box.top + 60 + i * 70,
                self.valikko_box.width - 30,
                55
            )


    #funktio joka käsittelee miten päivitys boxi avautuu
    def käsittele_tapahtuma(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1: #jos klikkaat hiiren vasemmalla
            if self.pelaaja.rect.collidepoint(event.pos):   #jos klikkaat pelaajaa
                self.valikko_auki = not self.valikko_auki
                #print("Valikko auki:", self.valikko_auki)

            #Tarkistetaan mitä upgrade nappia painetaan
            if self.valikko_auki:
                for p in self.päivitykset:
                    if p["rect"].collidepoint(event.pos):
                        print("Ostettiin: ", p["nimi"])

    #piirtää upgrade valikon
    def piirrä_valikko(self):
        pygame.draw.rect(self.näyttö, (40, 40, 40), self.valikko_box, border_radius=12)
        pygame.draw.rect(self.näyttö, "white", self.valikko_box, width=3, border_radius=12)

        otsikko = self.fontti.render("Päivitykset", True, "white")
        self.näyttö.blit(otsikko, otsikko.get_rect(midtop=(self.valikko_box.centerx, self.valikko_box.top + 15)))

    #piirtää päivitysnapit
    def piirrä_päivitykset(self):
        #käy läpi päivitykset
        for p in self.päivitykset:
            #piirrä boxit
            pygame.draw.rect(self.näyttö, (60, 60, 60), p["rect"], border_radius=8)
            pygame.draw.rect(self.näyttö, "white", p["rect"], width=2, border_radius=8)

            #nimi ja taso, sekä hinta
            nimi_teksti = self.pieni_fontti.render(f"{p['nimi']} (Lv {p['taso']})", True, "white")
            hinta_teksti = self.pieni_fontti.render(f"Hinta: {p['hinta']}", True, "white")

            #piirtää tekstin nappien päälle
            self.näyttö.blit(nimi_teksti, nimi_teksti.get_rect(midleft=(p["rect"].left + 10, p["rect"].centery - 10)))
            self.näyttö.blit(hinta_teksti, hinta_teksti.get_rect(midleft=(p["rect"].left + 10, p["rect"].centery + 10)))

    def piirrä(self):

        #Piirrä upgrade GUI jos valikko on auki myös upgrade napit
        if self.valikko_auki:
            self.piirrä_valikko()
            self.piirrä_päivitykset()