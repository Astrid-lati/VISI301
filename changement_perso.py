import pygame

def changer_perso(type_perso):
    if type_perso == 1 :
        nb_saut_perso = 2  
        nb_dash_perso = 0 
        saut = -12
        vitesse_max = 6
    
    elif type_perso == 2 :
        nb_saut_perso = 1
        nb_dash_perso = 1
        saut = -11
        vitesse_max = 10
                        
    elif type_perso == 3 :
        nb_saut_perso = 1
        nb_dash_perso = 0
        saut = -13
        vitesse_max = 8
    return nb_saut_perso, nb_dash_perso, saut, vitesse_max
            


def couldawn(perso_voulu, perso_actuelle, maintenant, fin_couldawn, seconde_couldawn):
    '''cette fonction change de perso si le perso voulu n'est pas bloqué,
    et bloque le perso qu'on quitte
    entree : perso_voulu (int) entre 1 et 3
             perso_actuelle (int) entre 1 et 3
             maintenant (int) temps actuel en millisecondes
             fin_couldawn (dict) {perso: heure en ms où son couldawn se termine}
             seconde_couldawn (int) durée du couldawn en secondes
    sortie : perso_actuelle (int) le perso après la tentative de changement
    '''
    if perso_voulu != perso_actuelle and maintenant > fin_couldawn[perso_voulu]:
        fin_couldawn[perso_actuelle] = maintenant + (seconde_couldawn * 1000)
        perso_actuelle = perso_voulu
    return perso_actuelle

def afficher_couldawn(fenetre, largeur_fenetre, longueur_fenetre):
    vert = (0, 255, 0)
    rouge = (255, 0, 0) 
    bleu = (0, 0, 255)
    pygame.draw.rect(fenetre, vert, (largeur_fenetre // 2 - 84 , longueur_fenetre - 80, 35, 35))
    pygame.draw.rect(fenetre, rouge, (largeur_fenetre // 2 -12, longueur_fenetre - 80, 35, 35))
    pygame.draw.rect(fenetre, bleu, (largeur_fenetre // 2 + 60, longueur_fenetre - 80, 35, 35))
    #fenetre.blit(image, (largeur_fenetre // 2 - 84, longueur_fenetre - 80))
    #fenetre.blit(image, (largeur_fenetre // 2 -12, longueur_fenetre - 80))
    #fenetre.blit(image, (largeur_fenetre // 2 + 60, longueur_fenetre - 80))




def afficher_lettre(fenetre, police, largeur_fenetre, longueur_fenetre):
    blanc = (255, 255, 255)
    lettre_f = police.render("F", True, blanc)
    lettre_g = police.render("G", True, blanc)
    lettre_h = police.render("H", True, blanc)

    fenetre.blit(lettre_f, (largeur_fenetre // 2 - 84 + 10, longueur_fenetre - 45))
    fenetre.blit(lettre_g, (largeur_fenetre // 2 - 12 + 10, longueur_fenetre - 45))
    fenetre.blit(lettre_h, (largeur_fenetre // 2 + 60 + 10, longueur_fenetre - 45))




def peut_sauter(au_sol, nb_saut, nb_saut_perso):
    """dit si le perso peut sauter, et met à jour le nombre de sauts restants
    au_sol : bool, vrai si un bloc est juste sous les pieds
    nb_saut : int, sauts restants
    nb_saut_perso : int, sauts maximum du perso
    sortie : (saut_possible, nb_saut)
    """
    if au_sol:
        return nb_saut > 0, nb_saut

    # en l'air sans avoir sauté : le saut qui part du sol est perdu
    if nb_saut == nb_saut_perso:
        nb_saut -= 1

    # en l'air, seuls les persos à plusieurs sauts peuvent encore sauter
    return nb_saut > 0 and nb_saut_perso > 1, nb_saut