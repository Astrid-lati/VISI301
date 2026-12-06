
import pygame


def respawn(personnage1, vitesse_y, temps_depar,bloc_tenu):
    personnage1.y = 0
    personnage1.x = 100
    vitesse_y = 100
    temps_depart = pygame.time.get_ticks()
    bloc_tenu = None
    return personnage1, vitesse_y, temps_depart, bloc_tenu
