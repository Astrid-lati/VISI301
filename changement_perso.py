import pygame

def changer_perso(personnage1, type_perso):
    if type_perso == 1 :
        nb_saut_perso = 2  
        nb_dash_perso = 0 
        saut = -10
    
    elif type_perso == 2 :
        nb_saut_perso = 1
        nb_dash_perso = 1
        saut = -10
                        
    elif type_perso == 3 :
        nb_saut_perso = 1
        nb_dash_perso = 0
        saut = -20
    return nb_saut_perso, nb_dash_perso, saut
            
            