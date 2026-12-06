class Bouton():
    def __init__(self, x, y , image):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.clicked = False

    def draw(self, pygame, fenetre):
        action = False

        pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                action = True
                self.clicked = True

        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False

        fenetre.blit(self.image, self.rect)
        return action

    def draw_manette(self, manette_bouton, fenetre):
        action = False
        if manette_bouton == 1 and self.clicked == False:
            action = True
            self.clicked = True

        if manette_bouton == 0:
            self.clicked = False

        fenetre.blit(self.image, self.rect)

        return action