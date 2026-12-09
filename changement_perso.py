import pygame

def changer_perso(type_perso):
    if type_perso == 1 :
        nb_saut_perso = 2  
        nb_dash_perso = 0 
        saut = -11
        vitesse_max = 6
    
    elif type_perso == 2 :
        nb_saut_perso = 1
        nb_dash_perso = 1
        saut = -13
        vitesse_max = 10
                        
    elif type_perso == 3 :
        nb_saut_perso = 1
        nb_dash_perso = 0
        saut = -13
        vitesse_max = 8
    return nb_saut_perso, nb_dash_perso, saut, vitesse_max
            
            