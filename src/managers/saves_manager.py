
class SavesManager:
    def __init__(self):
        pass
    """
    On sauvegarde:
    - Derniere sauvegarde
    - Personnage
    - Nom
    - temps de jeu?
    - PV
    - MP
    - OBJET
    - SKILLS
    - niveau du donjon
    - niveau du personnage
    """

    def save_game(self,game):
        with open() as f:
            f.write(game)
        pass

    def load_game(self,slot_number):
        f = open("save"+slot_number+".bly",'r')
        pass