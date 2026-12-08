import pygame

#Pelaaja olio
class Pelaaja:

    def __init__(self, x, y, playerhealth, koko, väri): #Mitä pelaaja tuo mukanaan
        self.playerhealth = playerhealth
        self.koko = koko
        self.väri = väri

        #Käytetään esim näytölle piirtämiseen
        self.rect = pygame.Rect(x, y, koko, koko)

        #hitbox vähän pienempi kuin perus rect
        self.hitbox = self.rect.inflate(-8, -8)


    def piirrä(self, näyttö):   #funktio joka piirtää pelaajan näytölle

        #Piirtää pelaajan rangen
        mouse_pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(mouse_pos):
            areaRange = 200  #kuinka iso alue on
            
            range_surface = pygame.Surface((areaRange * 2, areaRange * 2), pygame.SRCALPHA)
            
            pygame.draw.circle(range_surface, (255, 0, 0, 100), (areaRange, areaRange), areaRange)
            
            näyttö.blit(range_surface, (self.rect.centerx - areaRange, self.rect.centery - areaRange))

            
        #Piirtää pelaajan kuvan
        pygame.draw.rect(näyttö, self.väri, (self.rect))

        #Piirtää hitboxin Vain testausta varten
        pygame.draw.rect(näyttö, "red", self.hitbox, 2)