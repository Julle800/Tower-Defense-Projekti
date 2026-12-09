import pygame

#Pelaaja olio
class Pelaaja:

    def __init__(self, x, y, playerhealth, koko, väri, areaRange): #Mitä pelaaja tuo mukanaan
        self.playerhealth = playerhealth
        self.koko = koko
        self.väri = väri
        self.areaRange = areaRange #Pelaajan range

        #Käytetään esim näytölle piirtämiseen
        self.rect = pygame.Rect(x, y, koko, koko)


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

        #Piirtää hitboxin Vain testausta varten
        #pygame.draw.rect(näyttö, "red", self.rect, 2)