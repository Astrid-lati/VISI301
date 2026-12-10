import pygame
import background
import bloc_mobile

tile_size = 50

class Niveau:
    def __init__(self, fichier_niveau):
        self.tile_list = []
        self.level_row = []
        self.blocs_mobiles = []
        self.arrivee = []

        obs1 = background.load_image('samples/sol1.png', tile_size, tile_size)
        obs2 = background.load_image('samples/plateforme_2.png', tile_size, tile_size)
        obs3 = background.load_image('samples/plateforme_1.png', tile_size, tile_size)
        obs4 = background.load_image('samples/caisse.png', tile_size, tile_size)
        obs5 = background.load_image('samples/arrivee.png', tile_size, tile_size)
        obs6 = background.load_image('samples/sol2.png', tile_size, tile_size)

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
                    self.tile_list.append((obs1, obs1_rect))
                elif tile == '2':
                    rect_x = col_count * tile_size
                    rect_y = row_count * tile_size
                    obs2_rect = background.obstacle_rect(obs2, rect_x, rect_y, tile_size, tile_size)
                    self.tile_list.append((obs2, obs2_rect))
                elif tile == '3':
                    rect_x = col_count * tile_size
                    rect_y = row_count * tile_size
                    obs3_rect = background.obstacle_rect(obs3, rect_x, rect_y, tile_size, tile_size)
                    self.tile_list.append((obs3, obs3_rect))
                elif tile == '4':
                    rect_x = col_count * tile_size
                    rect_y = row_count * tile_size
                    obs4_rect = background.obstacle_rect(obs4, rect_x, rect_y, tile_size, tile_size)
                    self.blocs_mobiles.append(bloc_mobile.BlocMobile(obs4, obs4_rect))
                elif tile == '5':
                    rect_x = col_count * tile_size
                    rect_y = row_count * tile_size
                    obs5_rect = background.obstacle_rect(obs5, rect_x, rect_y, tile_size, tile_size)
                    self.arrivee.append((obs5, obs5_rect))
                elif tile == '6':
                    rect_x = col_count * tile_size
                    rect_y = row_count * tile_size
                    obs6_rect = background.obstacle_rect(obs6, rect_x, rect_y, tile_size, tile_size)
                    self.tile_list.append((obs6, obs6_rect))

    def draw(self, fenetre, camera_x):
        for tile in self.tile_list:
            fenetre.blit(tile[0], tile[1].move(-camera_x, 0))
        for tile in self.arrivee:
            fenetre.blit(tile[0], tile[1].move(-camera_x, 0))

    def list_rect(self):
        return [tile[1] for tile in self.tile_list]

    def list_blocs_mobiles(self):
        return self.blocs_mobiles

    def list_arrivee(self):
        return [tile[1] for tile in self.arrivee]

    def largeur(self):
        if self.level_row:
            return len(self.level_row[0] * tile_size)
        return 0
    
    def reinitialiser_blocs(self):
        for bloc_m in self.blocs_mobiles:
            bloc_m.reinitialiser()