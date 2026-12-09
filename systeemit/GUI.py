import pygame

class GUI:

    def __init__(self, näyttö):

        self.näyttö = näyttö
        self.font = pygame.font.SysFont("Arial", 14)

    #Tänne ainakin upgrade GUI Game Overin voi hoitaa peli.py ja Score ja aika GUI omassa scriptissään
    def piirrä(self):
        pass