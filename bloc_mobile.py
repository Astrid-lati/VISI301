import pygame
import fct_collisions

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

        bloc = fct_collisions.colision_dessus(obstacles, self.rect, self.vitesse_y)
        if bloc != None:
            self.rect.bottom = bloc.top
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

    def deplacer_x(self, dx, obstacles):
        """déplace le bloc horizontalement, s'arrête contre le premier obstacle
        et renvoie le déplacement réellement effectué"""
        if dx == 0:
            return 0
        x_avant = self.rect.x
        self.rect.x += dx

        # le bloc va vers la droite et touche le côté gauche d'un obstacle
        bloc = fct_collisions.colision_gauche(obstacles, self.rect, dx)
        if bloc != None:
            self.rect.right = bloc.left

        # le bloc va vers la gauche et touche le côté droit d'un obstacle
        bloc = fct_collisions.colision_droite(obstacles, self.rect, dx)
        if bloc != None:
            self.rect.left = bloc.right

        return self.rect.x - x_avant

    def cote_du_joueur(self, joueur):
        """renvoie 1 si le bloc est collé à droite du joueur,
        -1 s'il est collé à gauche, 0 sinon"""
        # bloc à droite : le joueur décalé vers la droite le toucherait
        if fct_collisions.colision_gauche([self.rect], joueur.move(3, 0), 1) != None:
            return 1
        # bloc à gauche : le joueur décalé vers la gauche le toucherait
        if fct_collisions.colision_droite([self.rect], joueur.move(-3, 0), -1) != None:
            return -1
        return 0