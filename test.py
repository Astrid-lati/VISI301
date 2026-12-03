import pygame 
from changement_perso import changer_perso
import fct_collisions
import background
import fct_dash
#import niveau
import respawn

pygame.init()
pygame.joystick.init()

fenetre = pygame.display.set_mode((800,600))

police = pygame.font.SysFont(None, 36)
temps_depart = pygame.time.get_ticks()

horloge = pygame.time.Clock()
fps = 60

joy = None
if pygame.joystick.get_count() > 0:
    joy = pygame.joystick.Joystick(0)
    joy.init()

main_menu = True

tile_size = 50

class Niveau:
    def __init__(self, fichier_niveau):
        self.tile_list = []
        self.level_row = []

        obs1 = background.load_image('samples/sol6.png', tile_size, tile_size)
        obs2 = background.load_image('samples/plateforme_2.png', tile_size, tile_size)
        obs3 = background.load_image('samples/plateforme_1.png', tile_size, tile_size)

        row_count = 0
        with open(fichier_niveau, 'r', encoding="utf-8") as fichier:
            for row in fichier:
                clean_row = row.strip()
                if clean_row:
                    self.level_row.append(clean_row)

        for row_count, row in enumerate(self.level_row):
            for col_count, tile in enumerate(row):
                if tile == '1':
                    rect_x = col_count * tile_size
                    rect_y = row_count * tile_size
                    obs1_rect = background.obstacle_rect(obs1, rect_x, rect_y, tile_size, tile_size)
                    tile = (obs1, obs1_rect) 
                    self.tile_list.append(tile)
                if tile == '2':
                    rect_x = col_count * tile_size
                    rect_y = row_count * tile_size
                    obs2_rect = background.obstacle_rect(obs2, rect_x, rect_y, tile_size, tile_size)
                    tile = (obs2, obs2_rect) 
                    self.tile_list.append(tile)
                if tile == '3':
                    rect_x = col_count * tile_size
                    rect_y = row_count * tile_size
                    obs3_rect = background.obstacle_rect(obs3, rect_x, rect_y, tile_size, tile_size)
                    tile = (obs3, obs3_rect) 
                    self.tile_list.append(tile)   

    def draw(self,fenetre,camera_x):
        for tile in self.tile_list:
            fenetre.blit(tile[0], tile[1].move(-camera_x, 0))

    def list_rect(self):
        lst = []
        for tile in self.tile_list:
            lst.append(tile[1])
        return lst

    def largeur (self):
        return len (self.level_row[0]) * tile_size


# joueur
personnage1 = pygame.Rect(100, 100, 30, 30)
type_perso = 1


#statistique
vitesse_y = 0
vitesse_x = 0


saut = -10
nb_saut_perso = 2        # nombre de saut qu'as un personnage
nb_saut = nb_saut_perso  # nombre de saut restant au personnage


vitesse_dash = 40        # pixels par image pendant le dash
duree_dash = 5           # nombre d'images du dash 
dash_restant = 0         # images de dash qu'il reste à faire
direction_dash = 0       # 1 = droite, -1 = gauche, 0 = pas de dash 
nb_dash_perso = 0
nb_dash = nb_dash_perso


gravite = 0.75
vitesse_max = 10
velocite = 2             # accélération
frottement = 2           # freinage quand on relâche



#couleur 
vert = (0,255,0)
noir = (0,0,0)
rouge = (255,0,0)
bleu = (0,0,255)
blanc = (255,255,255)
marron = (100,100,100)  # n'as rien d'un marron

miliseconde = 0
minutes = 0
secondes = 0
centieme_de_seconde = 0

mort = False

fond = background.creation_fond('samples/Background.png')
fond_acceuil = background.creation_fond('samples/Background2.png')

class Button():
    def __init__(self, x, y , image):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.clicked = False

    def draw(self):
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

    def draw_manette(self, manette_bouton):
        action = False
        if manette_bouton == 1 and self.clicked == False:
            action = True
            self.clicked = True

        if manette_bouton == 0:
            self.clicked = False

        fenetre.blit(self.image, self.rect)

        return action


def draw_grid():
    for line in range(0,17):
        pygame.draw.line(fenetre, (255,255,255), (0, line * tile_size), (800, line * tile_size))
        pygame.draw.line(fenetre, (255,255,255), (line * tile_size, 0), (line * tile_size, 600))
    

img_start = background.load_image('samples/bouton_start.png', 72, 72)
start_button = Button(200,250, img_start)
img_exit = background.load_image('samples/bouton_exit.png', 72, 72)
exit_button = Button(500, 250, img_exit)



world = Niveau('niveau1.txt')

liste_bloc = world.list_rect()
largeur_niveau = world.largeur()
largeur_fenetre = 800
longueur_fenetre = 600

axe_x = 0
bouton0 = 0
bouton1 = 0
ouvert = True

while ouvert : 
    bouton0 = 0
    bouton1 = 0
    touches = pygame.key.get_pressed()
                    
    # touche de deplacement 
    gauche = touches[pygame.K_LEFT] or touches[pygame.K_q]
    droite = touches[pygame.K_RIGHT] or touches[pygame.K_d]
    # touches[pygame.K_j]

    # boucle pour la fermeture de la page 
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            ouvert = False

        if event.type == pygame.JOYAXISMOTION:
            #print(event)
            if event.axis == 0:
                axe_x = event.value

        if event.type == pygame.JOYBUTTONDOWN:
            #activation du dash 
            if event.button == 6 and direction_dash != 0:
                vitesse_x, vitesse_y, dash_restant, direction_dash = fct_dash.mise_a_jour_dash(direction_dash, dash_restant, vitesse_dash, vitesse_max)

            au_sol = fct_collisions.colision_dessus(liste_bloc, personnage1.move(0, 1), 0) != None
            #activation du saut
            if event.button == 4 and nb_saut > 0 and (au_sol or nb_saut_perso > 1):
                vitesse_y = saut
                nb_saut -= 1

            #perso vert
            if event.button == 5:
                type_perso = 1
                nb_saut_perso, nb_dash_perso, saut = changer_perso(personnage1, type_perso)

            #perso rouge
            if event.button == 2:
                type_perso = 2
                nb_saut_perso, nb_dash_perso, saut = changer_perso(personnage1, type_perso)

            #perso bleu
            if event.button == 3:
                type_perso = 3
                nb_saut_perso, nb_dash_perso, saut = changer_perso(personnage1, type_perso)

            #respawn
            if event.button == 8:
                personnage1, vitesse_y, temps_depart = respawn.respawn(personnage1, vitesse_y, temps_depart)

            #
            if event.button == 0:
                bouton0 = 1


            if event.button == 1:
                bouton1 = 1

            if event.button == 7:
                main_menu = not main_menu

        # on enclanche le saut si l'espace ou la fleche du haut est apuier et si il reste des saut
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_SPACE, pygame.K_UP):
            au_sol = fct_collisions.colision_dessus(liste_bloc, personnage1.move(0, 1), 0) != None
            if nb_saut > 0 and (au_sol or nb_saut_perso > 1):
                vitesse_y = saut
                nb_saut -= 1
        

        #Activation du dash vers la droite
        nb_dash, direction_dash, dash_restant = fct_dash.activation_dash(event, droite, gauche, nb_dash, direction_dash, dash_restant, duree_dash)

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_f:
                type_perso = 1
                nb_saut_perso, nb_dash_perso, saut = changer_perso(personnage1, type_perso)
            elif event.key == pygame.K_g:
                type_perso = 2
                nb_saut_perso, nb_dash_perso, saut = changer_perso(personnage1, type_perso)
            elif event.key == pygame.K_h:
                type_perso = 3
                nb_saut_perso, nb_dash_perso, saut = changer_perso(personnage1, type_perso)



    #creation des image a afficher 
    fenetre.fill(noir)

    if main_menu == True:
        background.insertion_fond(fenetre, fond_acceuil)
        if start_button.draw() or start_button.draw_manette(bouton0):
                main_menu = False
                temps_depart = pygame.time.get_ticks()
        if exit_button.draw() or exit_button.draw_manette(bouton1):
            ouvert = False

    else :
        # calcul de la vitesse horizontale si l'on presse une touche de deplacement 
        if direction_dash != 0:
            vitesse_x, vitesse_y, dash_restant, direction_dash = fct_dash.mise_a_jour_dash(direction_dash, dash_restant, vitesse_dash, vitesse_max)
        else:    
            if gauche and not droite:
                vitesse_x = max(vitesse_x - velocite, -vitesse_max)
    
            elif droite and not gauche:
                vitesse_x = min(vitesse_x + velocite, vitesse_max)
    
            if abs(axe_x) > 0.2:
                #déplacement avec le joystick vers la gauche
                if axe_x > 0:
                    vitesse_x = min(vitesse_x + velocite, vitesse_max)
                else:
                    vitesse_x = max(vitesse_x - velocite, -vitesse_max)
    
            else:
                # aucune touche ou les deux on ralentit vers 0
                if vitesse_x > 0:
                    vitesse_x = max(vitesse_x - frottement, 0)
    
                elif vitesse_x < 0:
                    vitesse_x = min(vitesse_x + frottement, 0)
    
        # déplacement horizontal
        personnage1.x += vitesse_x
    
        # on aplique les colision en x
        bloc = fct_collisions.colision_droite (liste_bloc, personnage1, vitesse_x)
        if bloc != None:
            vitesse_x = 0
            personnage1.left = bloc.right
        
        
        bloc = fct_collisions.colision_gauche (liste_bloc, personnage1, vitesse_x)
        if bloc != None:
            vitesse_x = 0
            personnage1.right = bloc.left
    
        # calcule de la vitesse de chute 
        vitesse_y += gravite
        # déplacement vertical
        personnage1.y += vitesse_y
    
        # on aplique les colision en y
        bloc = fct_collisions.colision_dessus (liste_bloc, personnage1, vitesse_y)
        if bloc != None:
            vitesse_y = 0
            personnage1.bottom = bloc.top
            nb_saut = nb_saut_perso
            nb_dash = nb_dash_perso
                
    
        bloc = fct_collisions.colision_dessous (liste_bloc, personnage1, vitesse_y)
        if bloc != None:
            vitesse_y = 0
            personnage1.top = bloc.bottom


         # respawn
        if touches[pygame.K_j]:
            personnage1, vitesse_y, temps_depart = respawn.respawn(personnage1, vitesse_y, temps_depart)

        if personnage1.y > longueur_fenetre+100:
            personnage1, vitesse_y, temps_depart = respawn.respawn(personnage1, vitesse_y, temps_depart)
            timeur_mort = pygame.time.get_ticks()
            mort = True
    
        # position de la camera
        camera_x = personnage1.centerx - largeur_fenetre // 2
        camera_x = max(0, min(camera_x, largeur_niveau - largeur_fenetre))
    
         # calcul timer
        miliseconde = pygame.time.get_ticks() - temps_depart
        minutes = miliseconde // 60000
        secondes = (miliseconde // 1000) % 60
        centieme_de_seconde = (miliseconde // 10) % 100
        texte = police.render("Temps : " + str(minutes) + ":" + str(secondes) + ":" + str(centieme_de_seconde), True, blanc)

        background.insertion_fond(fenetre, fond)     # on met le fond
        world.draw(fenetre, camera_x)
        #draw_grid()

        if type_perso == 1:
            pygame.draw.rect(fenetre, vert, personnage1.move(-camera_x, 0))
        elif type_perso == 2:
            pygame.draw.rect(fenetre, rouge, personnage1.move(-camera_x, 0))
        else:
            pygame.draw.rect(fenetre, bleu, personnage1.move(-camera_x, 0))

        #timer
        fenetre.blit(texte, (largeur_fenetre // 2 -90, 20)) 

        if mort:    # Affiche GAME OVER pendant 3 secondes si le joueur est mort
            texte_mort = police.render("GAME OVER", True, rouge)
            fenetre.blit(texte_mort, (largeur_fenetre // 2 - 100, longueur_fenetre // 2 -100))
            if pygame.time.get_ticks() - timeur_mort > 3000:  
                mort = False

    # affichage du resultat
    pygame.display.flip()
    horloge.tick(fps)



pygame.quit()