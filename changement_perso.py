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

