import niveau
import respawn


def charger_niveau(fichier):
    """charge un niveau et renvoie tout ce dont main a besoin
    sortie : world, liste_bloc, blocs_mobiles, liste_collision, largeur_niveau, arrivee
    """
    world = niveau.Niveau(fichier)
    liste_bloc = world.list_rect()
    blocs_mobiles = world.list_blocs_mobiles()
    liste_collision = liste_bloc + [b.rect for b in blocs_mobiles]
    largeur_niveau = world.largeur()
    arrivee = world.list_arrivee()
    return world, liste_bloc, blocs_mobiles, liste_collision, largeur_niveau, arrivee


def recommencer(personnage1, vitesse_y, temps_depart, bloc_tenu,
                world, nb_saut_perso, nb_dash_perso):
    """remet le joueur, le timer et les blocs au départ
    sortie : personnage1, vitesse_x, vitesse_y, temps_depart, bloc_tenu,
             direction_dash, nb_saut, nb_dash
    """
    personnage1, vitesse_y, temps_depart, bloc_tenu = respawn.respawn(personnage1, vitesse_y, temps_depart, bloc_tenu)
    vitesse_x = 0
    vitesse_y = 0
    direction_dash = 0
    nb_saut = nb_saut_perso
    nb_dash = nb_dash_perso
    world.reinitialiser_blocs()
    return personnage1, vitesse_x, vitesse_y, temps_depart, bloc_tenu, direction_dash, nb_saut, nb_dash


def ecran_fin(pygame, fenetre, fond_fin, texte_timer, refaire_button, suivant_button,
              bouton0, bouton1, a_un_suivant, largeur_fenetre):
    """affiche l'écran de fin de niveau
    sortie : "refaire", "suivant" ou None si aucun bouton n'a été cliqué
    """
    fenetre.blit(fond_fin, (0, 0))
    fenetre.blit(texte_timer, texte_timer.get_rect(center=(largeur_fenetre // 2, 250)))

    action = None

    if refaire_button.draw(pygame, fenetre) or refaire_button.draw_manette(bouton0, fenetre):
        action = "refaire"

    if a_un_suivant:
        if suivant_button.draw(pygame, fenetre) or suivant_button.draw_manette(bouton1, fenetre):
            action = "suivant"

    return action