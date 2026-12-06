import pygame
import background

class BlocMobile:
    def __init__(self, x, y, largeur=40, hauteur=40, image=None, couleur=(150, 100, 50)):
        self.rect = pygame.Rect(x, y, largeur, hauteur)
        self.vitesse_y = 0
        self.depart = (x, y)
        self.image = image
        self.couleur = couleur

    def mise_a_jour(self, obstacles, gravite):
        """fait tomber le bloc et le pose sur le premier obstacle touché"""
        self.vitesse_y += gravite-0.25
        self.rect.y += self.vitesse_y

        i = self.rect.collidelist(obstacles)
        if i != -1:
            self.rect.bottom = obstacles[i].top
            self.vitesse_y = 0

    # remise à zéro de la position du bloc quand respawn 
    def reinitialiser(self):
        self.rect.topleft = self.depart
        self.vitesse_y = 0

    def draw(self, fenetre, camera_x):
        if self.image is not None:
            fenetre.blit(self.image, self.rect.move(-camera_x, 0))
        else:
            pygame.draw.rect(fenetre, self.couleur, self.rect.move(-camera_x, 0))