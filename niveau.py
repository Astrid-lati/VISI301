import background
import bloc_mobile

tile_size = 50

class Niveau:
    def __init__(self, fichier_niveau):
        self.tile_list = []
        self.level_row = []
        self.blocs_mobiles = []

        obs1 = background.load_image('samples/sol6.png', tile_size, tile_size)
        obs2 = background.load_image('samples/plateforme_2.png', tile_size, tile_size)
        obs3 = background.load_image('samples/plateforme_1.png', tile_size, tile_size)
        obs4 = background.load_image('samples/caisse.png', tile_size, tile_size)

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
                    self.blocs_mobiles.append(bloc_mobile.BlocMobile(col_count * tile_size, row_count * tile_size, tile_size, tile_size, obs4))

    def draw(self, fenetre, camera_x):
        for tile in self.tile_list:
            fenetre.blit(tile[0], tile[1].move(-camera_x, 0))

    def list_rect(self):
        return [tile[1] for tile in self.tile_list]

    def list_blocs_mobiles(self):
        return self.blocs_mobiles

    def largeur(self):
        if self.level_row:
            return len(self.level_row[0] * tile_size)
        return 0