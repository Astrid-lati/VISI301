import pygame 
import changement_perso
import fct_collisions
import background
import fct_dash
import niveau
import nombre_etoile
import respawn
import bouton
import bloc_mobile
import gestion_niveau

pygame.init()
pygame.joystick.init()

fenetre = pygame.display.set_mode((800, 600), pygame.SCALED | pygame.FULLSCREEN)

police = pygame.font.SysFont(None, 36)
temps_depart = pygame.time.get_ticks()

horloge = pygame.time.Clock()
fps = 60


joy = None
if pygame.joystick.get_count() > 0:
    joy = pygame.joystick.Joystick(0)
    joy.init()

# joueur
personnage1 = pygame.Rect(0, 0, 30, 30)
type_perso = 1

#statistique
vitesse_y = 0
vitesse_x = 0

pos_y = personnage1.y

saut = -11
nb_saut_perso = 2        # nombre de saut qu'a un personnage
saut = -12
nb_saut_perso = 2        # nombre de saut qu'as un personnage
nb_saut = nb_saut_perso  # nombre de saut restant au personnage


vitesse_dash = 40        # pixels par image pendant le dash
duree_dash = 6           # nombre d'images du dash 
dash_restant = 0         # images de dash qu'il reste à faire
direction_dash = 0       # 1 = droite, -1 = gauche, 0 = pas de dash 
nb_dash_perso = 0
nb_dash = nb_dash_perso

bloc_tenu = None         # le bloc que le perso bleu tient en ce moment
cote = 0                 # 1 = bloc à droite du joueur, -1 = à gauche
vitesse_pousse = 4       # vitesse max quand on tient un bloc


gravite = 0.75
vitesse_max = 6
velocite = 2             # accélération
frottement = 2           # freinage quand on relâche


#couleur 
vert = (0,255,0)
noir = (0,0,0)
rouge = (255,0,0)
bleu = (0,0,255)
blanc = (255,255,255)
marron = (100,100,100)  # n'a rien d'un marron


miliseconde = 0
minutes = 0
secondes = 0
centieme_de_seconde = 0

fin_cooldown = {1: 0, 2: 0, 3: 0}
COULDAWN = 2  # secondes de couldown entre deux changements de perso
touches_perso = {pygame.K_f: 1, pygame.K_g: 2, pygame.K_h: 3}
boutons_perso = {5: 1, 2: 2, 3: 3}

mort = False

# caracteristique mode admin
mode_admin = False
vitesse_admin = 20


fond = background.creation_fond('samples/Background.png')
fond_acceuil = background.creation_fond('samples/Background2.png')
fond_fin = background.creation_fond('samples/Background2.png')

main_menu = True


img_start = background.load_image('samples/bouton_start.png', 72, 72)
start_button = bouton.Bouton(200,250, img_start)
img_exit = background.load_image('samples/bouton_exit.png', 72, 72)
exit_button = bouton.Bouton(500, 250, img_exit)
img_refaire = background.load_image('samples/bouton_refaire.png', 72, 72)
refaire_button = bouton.Bouton(250, 300, img_refaire)
img_suivant = background.load_image('samples/bouton_suivant.png', 72, 72)
suivant_button = bouton.Bouton(478, 300, img_suivant)

img_perso_vert = background.load_image('samples/Personnages/32x32_Mage_green_static.png', 30, 30)
img_perso_rouge = background.load_image('samples/Personnages/32x32_Mage_red_static.png', 30, 30)
img_perso_bleu = background.load_image('samples/Personnages/32x32_Mage_blue_static.png', 30, 30)


niveaux = ['niveau1.txt','niveau3.txt','niveau2.txt']
tuple_tmp_etoile = [((60)*1000, (45)*1000, (10)*1000), ((60)*1000, (45)*1000, (30)*1000), ((60)*1000, (45)*1000, (10)*1000)]  # temps pour obtenir 1, 2 ou 3 étoiles
niveau_actuel = 0
fin_niveau = False
temps_final = 0 

largeur_fenetre = 800
longueur_fenetre = 600

world, liste_bloc, blocs_mobiles, liste_collision, largeur_niveau, arrivee = gestion_niveau.charger_niveau(niveaux[niveau_actuel])


liste_bloc = world.list_rect()
blocs_mobiles = world.list_blocs_mobiles()
liste_collision = liste_bloc + [b.rect for b in blocs_mobiles]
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
    gauche = touches[pygame.K_LEFT] or touches[pygame.K_q]
    droite = touches[pygame.K_RIGHT] or touches[pygame.K_d]
    prise = touches[pygame.K_LSHIFT] or (joy is not None and joy.get_button(6))

    #boucle pour la fermeture de la page
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            ouvert = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                ouvert = False
            if event.key == pygame.K_F11:
                pygame.display.toggle_fullscreen()

        if event.type == pygame.JOYAXISMOTION:
            if event.axis == 0:
                axe_x = event.value

        if event.type == pygame.JOYBUTTONDOWN:
            #activation du dash 
            if event.button == 6 and direction_dash !=0:
                vitesse_x, vitesse_y, dash_restant, direction_dash = fct_dash.mise_a_jour_dash(direction_dash, dash_restant, vitesse_dash, vitesse_max)
                 
            # vrai si un bloc se trouve juste sous les pieds du personnage
            au_sol = fct_collisions.colision_dessus(liste_collision, personnage1.move(0, 1), 0) != None

            #activation du saut
            if event.button == 4 :
                saut_possible, nb_saut = changement_perso.peut_sauter(au_sol, nb_saut, nb_saut_perso)
                if saut_possible:
                    vitesse_y = saut
                    nb_saut -= 1

            #perso vert
            if not mode_admin and event.bouton in boutons_perso:
                        nouveau = changement_perso.couldawn(boutons_perso[event.bouton], type_perso,
                                                            pygame.time.get_ticks(), fin_cooldown, COULDAWN)
                        if nouveau != type_perso:
                            type_perso = nouveau
                            nb_saut_perso, nb_dash_perso, saut, vitesse_max = changement_perso.changer_perso(type_perso)
                            if type_perso == 2:
                                nb_dash = 1

            #respawn
            if event.button == 8:
                personnage1, vitesse_y, temps_depart, bloc_tenu = respawn.respawn(personnage1, vitesse_y, temps_depart, bloc_tenu)
                for bloc_m in blocs_mobiles:
                    bloc_m.reinitialiser()

            if event.button == 0:
                bouton0 = 1

            if event.button == 1:
                bouton1 = 1

            if event.button == 7:
                main_menu = not main_menu

            if event.button == 9:
                mode_admin = not mode_admin
                vitesse_x = 0
                vitesse_y = 0
                direction_dash = 0      # annule un dash en cours
                bloc_tenu = None


        if event.type == pygame.KEYDOWN and event.key in (pygame.K_SPACE, pygame.K_UP)and not mode_admin:
            au_sol = fct_collisions.colision_dessus(liste_collision, personnage1.move(0, 1), 0) != None
            saut_possible, nb_saut = changement_perso.peut_sauter(au_sol, nb_saut, nb_saut_perso)
            if saut_possible:
                vitesse_y = saut
                nb_saut -= 1

        #Activation du dash vers la droite
        nb_dash, direction_dash, dash_restant = fct_dash.activation_dash(event, droite, gauche, nb_dash, direction_dash, dash_restant, duree_dash)

        # on enclenche le saut si l'espace ou la fleche du haut est appuyée et s'il reste des sauts
        if event.type == pygame.KEYDOWN and not mode_admin and event.key in touches_perso:
            nouveau = changement_perso.couldawn(touches_perso[event.key], type_perso,
                                                pygame.time.get_ticks(), fin_cooldown, COULDAWN)
            if nouveau != type_perso:
                type_perso = nouveau
                nb_saut_perso, nb_dash_perso, saut, vitesse_max = changement_perso.changer_perso(type_perso)
                if type_perso == 2:
                    nb_dash = 1

        # activation du mode admin
        if event.type == pygame.KEYDOWN and event.key == pygame.K_k:
            mode_admin = not mode_admin
            vitesse_x = 0
            vitesse_y = 0
            direction_dash = 0      # annule un dash en cours
            bloc_tenu = None

    # création des images à afficher 
    fenetre.fill(noir)

    if main_menu:

        background.insertion_fond(fenetre, fond_acceuil)
        if start_button.draw(pygame, fenetre) or start_button.draw_manette(bouton0, fenetre):
            main_menu = False
            temps_depart = pygame.time.get_ticks()
        if exit_button.draw(pygame, fenetre) or exit_button.draw_manette(bouton1, fenetre):
            ouvert = False
    else:

        # vol libre : pas de gravité, pas de collisions, pas de mort
        if mode_admin:
            
            haut = touches[pygame.K_UP] or touches[pygame.K_z]
            bas = touches[pygame.K_DOWN] or touches[pygame.K_s]

            vx = 0
            vy = 0
            if gauche:
                vx -= vitesse_admin
            if droite:
                vx += vitesse_admin
            if haut:
                vy -= vitesse_admin
            if bas:
                vy += vitesse_admin

            personnage1.x += vx
            personnage1.y += vy 

            # on garde le perso dans le cadre du niveau 
            personnage1.x = max(0, min(personnage1.x, largeur_niveau - personnage1.width))
            personnage1.y = max(-200, min(personnage1.y, longueur_fenetre))

        elif not fin_niveau:

            # calcul de la vitesse horizontale si l'on presse une touche de déplacement 
            if direction_dash != 0:
                vitesse_x, vitesse_y, dash_restant, direction_dash = fct_dash.mise_a_jour_dash(direction_dash, dash_restant, vitesse_dash, vitesse_max)
            else:
                if gauche and not droite:
                    vitesse_x = max(vitesse_x - velocite, -vitesse_max)
                elif droite and not gauche:
                    vitesse_x = min(vitesse_x + velocite, vitesse_max)
                elif abs(axe_x) > 0.2:
                    if axe_x > 0:
                        vitesse_x = min(vitesse_x + velocite, vitesse_max)
                    else:
                        vitesse_x = max(vitesse_x - velocite, -vitesse_max)
                else:
                    # aucune touche ou les deux on ralentit vers 0
                    if vitesse_x > 0:
                        vitesse_x = max(vitesse_x - frottement, 0)
                    else:
                        vitesse_x = min(vitesse_x + frottement, 0)

            # si le perso bleu est en train de tenir un bloc, on le déplace avec lui
            if type_perso == 3 and prise:
                if bloc_tenu is None:
                    for bloc_m in blocs_mobiles:
                        c = bloc_m.cote_du_joueur(personnage1)
                        if bloc_tenu is None and c != 0:
                            bloc_tenu = bloc_m
                            cote = c
            else:
                bloc_tenu = None

            # déplacement horizontal
            if bloc_tenu is not None:
                # on tient un bloc : plus lent, et le bloc bouge en premier
                vitesse_x = max(-vitesse_pousse, min(vitesse_x, vitesse_pousse))

                obstacles_bloc = list(liste_bloc)
                for autre in blocs_mobiles:
                    if autre is not bloc_tenu:
                        obstacles_bloc.append(autre.rect)

                deplacement = bloc_tenu.deplacer_x(vitesse_x, obstacles_bloc)
                vitesse_x = deplacement          # si le bloc est bloqué, le joueur aussi
                personnage1.x += deplacement
            else:
                personnage1.x += vitesse_x

            # on applique les colision en x
            bloc = fct_collisions.colision_droite(liste_collision, personnage1, vitesse_x)
            if bloc != None:
                vitesse_x = 0
                personnage1.left = bloc.right

            bloc = fct_collisions.colision_gauche(liste_collision, personnage1, vitesse_x)
            if bloc != None:
                vitesse_x = 0
                personnage1.right = bloc.left

            # si un mur a arrêté le joueur en route, on recolle le bloc contre lui
            if bloc_tenu is not None:
                if cote == 1:
                    bloc_tenu.rect.left = personnage1.right
                else:
                    bloc_tenu.rect.right = personnage1.left

            # calcul de la vitesse de chute 
            if direction_dash != 0:
                vitesse_y = 0              # pas de chute pendant le dash
            else:
                vitesse_y += gravite
            # déplacement vertical
            # si le rect a été déplacé ailleurs (collision, respawn, mode admin), on se recale
            if personnage1.y != round(pos_y):
                pos_y = personnage1.y

            pos_y += vitesse_y
            personnage1.y = round(pos_y)

            # on applique les colision en y
            bloc = fct_collisions.colision_dessus(liste_collision, personnage1, vitesse_y)
            if bloc != None:
                vitesse_y = 0
                personnage1.bottom = bloc.top
                nb_saut = nb_saut_perso
                nb_dash = nb_dash_perso

            bloc = fct_collisions.colision_dessous(liste_collision, personnage1, vitesse_y)
            if bloc != None:
                vitesse_y = 0
                personnage1.top = bloc.bottom

            for bloc_m in blocs_mobiles:
                obstacles = liste_bloc + [b.rect for b in blocs_mobiles if b is not bloc_m] + [personnage1]
                bloc_m.mise_a_jour(obstacles, gravite)

            # si le bloc tombe (bord de plateforme) ou si le joueur saute trop haut, on le lâche
            if bloc_tenu is not None:
                if bloc_tenu.rect.top >= personnage1.bottom or bloc_tenu.rect.bottom <= personnage1.top:
                    bloc_tenu = None

            # respawn
            if touches[pygame.K_j]:
                personnage1, vitesse_y, temps_depart, bloc_tenu = respawn.respawn(personnage1, vitesse_y, temps_depart, bloc_tenu)
                for bloc_m in blocs_mobiles:
                    bloc_m.reinitialiser()

            # respawn si tombe dans le vide
            if personnage1.y > longueur_fenetre + 100:
                personnage1, vitesse_y, temps_depart, bloc_tenu = respawn.respawn(personnage1, vitesse_y, temps_depart, bloc_tenu)
                timeur_mort = pygame.time.get_ticks()
                mort = True
                for bloc_m in blocs_mobiles:
                    bloc_m.reinitialiser()

            if personnage1.collidelist(arrivee) != -1:
                fin_niveau = True
                temps_final = pygame.time.get_ticks() - temps_depart

        # position de la camera
        camera_x = personnage1.centerx - largeur_fenetre // 2
        camera_x = max(0, min(camera_x, largeur_niveau - largeur_fenetre))

        # calcul timer
        if fin_niveau:
            miliseconde = temps_final
        else:
            miliseconde = pygame.time.get_ticks() - temps_depart

        minutes = miliseconde // 60000
        secondes = (miliseconde // 1000) % 60
        centieme_de_seconde = (miliseconde // 10) % 100
        texte = police.render("Temps : " + str(minutes) + ":" + str(secondes) + ":" + str(centieme_de_seconde), True, blanc)

        background.insertion_fond(fenetre, fond_acceuil)  # on met le fond
        world.draw(fenetre, camera_x)

        for bloc_m in blocs_mobiles:
            bloc_m.draw(fenetre, camera_x)

        rect_affichage =  personnage1.move(-camera_x, 0)

        # couleur du personnage 
        if type_perso == 1:
           fenetre.blit(img_perso_vert, img_perso_vert.get_rect(center=rect_affichage.center))
        elif type_perso == 2:
            fenetre.blit(img_perso_rouge, img_perso_rouge.get_rect(center=rect_affichage.center))
        else :
            fenetre.blit(img_perso_bleu, img_perso_bleu.get_rect(center=rect_affichage.center))

        # blanc si admin
        if mode_admin:
            pygame.draw.rect(fenetre, blanc, rect_affichage)
            pygame.draw.rect(fenetre, blanc, personnage1.move(-camera_x, 0))
        else:
            changement_perso.afficher_couldawn(fenetre, largeur_fenetre, longueur_fenetre)
            changement_perso.afficher_lettre(fenetre, police, largeur_fenetre, longueur_fenetre)
        

        #timer
        fenetre.blit(texte, (largeur_fenetre // 2 - 90, 20))

        if mort:
            texte_mort = police.render("GAME OVER", True, rouge)
            fenetre.blit(texte_mort, (largeur_fenetre // 2 - 100, longueur_fenetre // 2 - 100))
            if pygame.time.get_ticks() - timeur_mort > 3000:
                mort = False

        if fin_niveau:
            if fin_niveau:
                action = gestion_niveau.ecran_fin(pygame, fenetre, fond_fin, texte, refaire_button, suivant_button,bouton0, bouton1, niveau_actuel + 1 < len(niveaux),largeur_fenetre)
                nb_etoiles = nombre_etoile.nombre_etoiles(tuple_tmp_etoile[niveau_actuel], temps_final)
                nombre_etoile.affiche_nb_etoiles(fenetre, nb_etoiles, background.load_image('samples/etoile.png', 75,75), background.load_image('samples/etoile_vide.png', 75, 75), largeur_fenetre)
            
            if action == "suivant":
                niveau_actuel += 1
                world, liste_bloc, blocs_mobiles, liste_collision, largeur_niveau, arrivee = gestion_niveau.charger_niveau(niveaux[niveau_actuel])

            if action is not None:
                personnage1, vitesse_x, vitesse_y, temps_depart, bloc_tenu, direction_dash, nb_saut, nb_dash = gestion_niveau.recommencer(
                    personnage1, vitesse_y, temps_depart, bloc_tenu, world, nb_saut_perso, nb_dash_perso)
                fin_niveau = False

    # affichage du resultat
    pygame.display.flip()
    horloge.tick(fps)
pygame.quit()