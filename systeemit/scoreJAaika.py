import pygame

class scoreJAaika:
    def __init__(self):
        self.pisteet = 0    #käytettävissä oleva määrä
        self.pisteet_yhteensä = 0   #kaikki ansaitut, ennätystä varten
        self.aika_ms = 0
        self.fontti = pygame.font.SysFont("arial", 24)


    #Funktio ajan päivitykseen jotta peli käyttää samaa kelloa peli.py
    def päivitä(self, dt):
        self.aika_ms += dt

    #Funktio pisteiden lisäämiseen
    def lisää_pisteitä(self, määrä=1):
        self.pisteet += määrä
        self.pisteet_yhteensä += määrä


    #Funktio pisteiden käytölle, palauttaa True jos osto onnistui jos ei niin False
    def kuluta(self, määrä):
        if self.pisteet >= määrä:
            self.pisteet -= määrä
            return True
        return False

    #funktio jotta aika näkyy sekunteinta myös
    def aika_sekunteina(self):
        return int(self.aika_ms // 1000)

    #piirtää näytölle score ja aika GUI
    def piirrä(self, näyttö):
        sekunnit = self.aika_sekunteina()
        min_, sek = divmod(sekunnit, 60)

        pisteteksti = self.fontti.render(f"Pisteet: {self.pisteet}", True, "black")
        aikateksti = self.fontti.render(f"Aika: {min_:02d}:{sek:02d}", True, "black")

        näyttö.blit(pisteteksti, (10, 10))
        näyttö.blit(aikateksti, (10, 40))