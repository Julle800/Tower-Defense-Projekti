import pygame

#Pelaaja olio
class Pelaaja:

    def __init__(self, x, y, playerhealth, koko, väri, areaRange): #Mitä pelaaja tuo mukanaan
        self.playerhealth = playerhealth
        self.max_health = playerhealth #jotta regen pysähtyy max healthiin
        self.regenrate = 0
        self.viime_regen = pygame.time.get_ticks()
        self.koko = koko
        self.väri = väri
        self.areaRange = areaRange #Pelaajan range

        #Käytetään esim näytölle piirtämiseen
        self.rect = pygame.Rect(x, y, koko, koko)

    def päivitä_regen(self):
        nyt = pygame.time.get_ticks()

        if self.playerhealth >= self.max_health or self.regenrate <= 0:
            self.viime_regen = nyt
            return

        kulunut = (nyt - self.viime_regen) / 1000   # sekunteina
        self.playerhealth = min(self.max_health, self.playerhealth + self.regen_per_sek * kulunut)
        self.viime_regen = nyt

    #Health bar piirtäminen täällä
    def piirrä_healthbar(self, näyttö):
        leveys = 60
        korkeus = 8
        x = self.rect.centerx - leveys // 2
        y = self.rect.top - 15

        osuus = max(0, self.playerhealth / self.max_health)
        väri = "green" if osuus > 0.3 else "red"

        pygame.draw.rect(näyttö, (60, 60, 60), (x, y, leveys, korkeus))            # tausta
        pygame.draw.rect(näyttö, väri, (x, y, int(leveys * osuus), korkeus))        # täyttö
        pygame.draw.rect(näyttö, "black", (x, y, leveys, korkeus), 1)               # reunus

    
    def onko_kantamalla(self, vihollinen):
        pelaaja_pos = pygame.math.Vector2(self.rect.center)
        return pelaaja_pos.distance_to(vihollinen.pos) <= self.areaRange


    def piirrä(self, näyttö):   #funktio joka piirtää pelaajan näytölle

        #Piirtää pelaajan rangen
        mouse_pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(mouse_pos):
            
            range_surface = pygame.Surface((self.areaRange * 2, self.areaRange * 2), pygame.SRCALPHA)
            
            pygame.draw.circle(range_surface, (255, 0, 0, 100), (self.areaRange, self.areaRange), self.areaRange)
            
            näyttö.blit(range_surface, (self.rect.centerx - self.areaRange, self.rect.centery - self.areaRange))


        #Piirtää pelaajan kuvan
        pygame.draw.rect(näyttö, self.väri, (self.rect))

        #piirtää healthbarin
        self.piirrä_healthbar(näyttö)

        #Piirtää hitboxin Vain testausta varten
        #pygame.draw.rect(näyttö, "red", self.rect, 2)