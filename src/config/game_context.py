from datetime import datetime
from math import ceil
from typing import Union

from managers import TextManager, TextLanguage,TextKey,TextMainButton


HEIGHT_SIZE =720

class Font:
    def __init__(self):
        self.font_type="Arial"
        self.font_size= ceil(HEIGHT_SIZE /33)


class WindowsSize:
    def __init__(self,height:int=1080):
        self.height = height
        self.width = self.height / 9 * 16

    def get_point(self):
        return self.width,self.height



############################################## MAIN CLASS #########################################################################

class GameContext:

    def __init__(self):
        self.font = Font()
        self.windows = WindowsSize(HEIGHT_SIZE)


        self.available_languages={
            language:TextManager(language) for language in TextLanguage
        }

        self.current_language = TextLanguage.FR
        self.text_manager = self.available_languages[TextLanguage.FR]


        self.save_date = 0
        self.gametime = 0


    def change_language(self, language:TextLanguage)-> None:
        self.current_language = language
        self.text_manager = self.available_languages[language]

    def read(self,key:Union[TextKey,TextMainButton],**kwargs):
        return self.text_manager.get(key)



    ################# SAVES AND LOADS IN CONTEXT ##################################

    def load_gamecontext(self,gametime):

        self.gametime = gametime

    def save_gamecontext(self):
        datetime.datetime.now()




    def save_game_info_context(self):
        print(self.gametime)
        # with open(".game_data.bly","w") as f:
        #
            # f.write()
            # f.write()
            # f.write()


    def load_game_info_context(self):
        print('loading game info')
        ### Slot used
        ### name of each slot
        ### time in each slot
        ### last save in each slot