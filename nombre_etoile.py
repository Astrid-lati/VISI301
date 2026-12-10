def nombre_etoiles(tuple_tmp_etoile,temps_joueur):
    """
    Cette fonction calcule le nombre d'étoiles obtenues par le joueur en fonction de ses performances dans le jeu.
    entree :
        tuple_tmp_etoile (tuple): Un tuple contenant les temps pour atteindre chaque objectif.
        temps_joueur (float): Le temps du joueur pour atteindre le dernier objectif.
    sortie :
        int: Le nombre d'étoiles obtenues par le joueur (0 à 3).
    """
    tmp1etoile, tmp2etoile, tmp3etoile = tuple_tmp_etoile
    res=0
    if temps_joueur > tmp1etoile:
        res = 0
    elif temps_joueur > tmp2etoile and temps_joueur <= tmp1etoile:
        res = 1
    elif temps_joueur > tmp3etoile and temps_joueur <= tmp2etoile:
        res = 2
    elif temps_joueur <= tmp3etoile:
        res = 3
    return res

def affiche_nb_etoiles(fenetre, nb_etoiles, image_etoile,image_etoile_vide, largeur_fenetre):
    """
    Cette fonction affiche le nombre d'étoiles obtenues par le joueur à l'écran.
    entree :
        fenetre (pygame.Surface): La surface de la fenêtre du jeu.
        nb_etoiles (int): Le nombre d'étoiles obtenues par le joueur (0 à 3).
        image_etoile (pygame.Surface): L'image représentant une étoile.
        image_etoile_vide (pygame.Surface): L'image représentant une étoile vide.
        largeur_fenetre (int): La largeur de la fenêtre du jeu.
    """

    for i in range(3):
            fenetre.blit(image_etoile_vide, (largeur_fenetre // 2 - 110 + i  * 75, 150))

    for i in range(nb_etoiles):
        fenetre.blit(image_etoile, (largeur_fenetre // 2 - 110 + i * 75, 150))