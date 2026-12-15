import json
import textwrap

from adventura.hra import Hra

class Engine:
    def __init__(self, hra, intro, outro):
        self._hra = hra
        self._intro = intro
        self._outro = outro

    def action(self):
        try:
            commands = input("Čo chceš urobiť?: ").split()
            verb = commands[0]
            noun = commands[1] if len(commands) > 1 else None
            if verb == "help":
                print()
                print("!!!!!!!!!!!! HELP !!!!!!!!!!!!!!!!!!!!")
                print("Z miestnosti sa vieš presunúť príkazom go a smer, ktorým sa chceš ubrať, napríklad go vychod.")
                print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!1!!!")
            elif verb == "go":
                self._hra.go(noun)
        except KeyboardInterrupt as ex:
            return True
        except Exception as ex:
            print()
            print("!!!!!!!!!!!! CHYBA !!!!!!!!!!!!!!!!!!!!")
            print("Nerozumiem príkazu. Ak si nevieš dať rady napíš help")
            print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!11!!")

    def intro(self):
        print(self._intro)
        input("Stlač Enter pre pokračovanie...")

    def game_over(self, msg):
        print()
        print("!!!!!!!!!!!! GAME OVER !!!!!!!!!!!!!!")
        print(msg)
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        print(self._outro)

    def describe(self):
        room = self._hra.active_room()
        player = self._hra.player
        print()
        print("--------------------------------------------------------------------------")
        print("Nachádzaš sa:", room.label)
        print("--------------------------------------------------------------------------")
        print("\n".join(textwrap.wrap(room.desc, width=70)))
        print()
        if len(room.exits) > 0:
            print("Môžeš ísť:", ", ".join(room.exits))
        print("--------------------------------------------------------------------------")

    def play(self):
        self.intro()
        while True:
            self.describe()
            game_over_msg = self._hra.game_over()
            if game_over_msg:
                self.game_over(game_over_msg)
                break
            should_quit = self.action()
            if should_quit:
                self.game_over("Vzdal si to skôr ako si stihol nájsť poklad!")
                break


    @classmethod
    def from_dict(cls, data):
        hra = Hra.from_dict(data)
        return cls(hra, data['intro'], data['outro'])

    @classmethod
    def load_game(cls, json_path):
        with open(json_path, encoding='utf-8') as json_file:
            data = json.load(json_file)
            return Engine.from_dict(data)

