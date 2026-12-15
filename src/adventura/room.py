class Room:
    def __init__(self, room_id, label, desc, exits=None, game_over=None):
        if exits is None:
            exits = []
        self._room_id = room_id
        self._label = label
        self._desc = desc
        self._exits = {exit["label"]: exit for exit in exits}
        self._game_over = game_over

    @classmethod
    def from_dict(cls, data):
        return cls(**data)

    @property
    def exits(self):
        return list(self._exits.keys())

    def exit(self, direction):
        return self._exits[direction]

    @property
    def game_over(self):
        return self._game_over

    @property
    def label(self):
        return self._label

    @property
    def desc(self):
        return self._desc




def test():
    test_room = Room.from_dict({"room_id": "1",
                                "label": "Čistinka",
                                "desc": "Stojíš na kraji čistinky",
                                "exits": [{
                                    "label": "zapad",
                                    "room_id": "2"
                                }, {
                                    "label": "vychod",
                                    "room_id": "3"
                                }]})
    assert test_room.label == "Čistinka"
    assert test_room.desc == "Stojíš na kraji čistinky"
    assert test_room.game_over is None
    assert test_room.exits == ["zapad", "vychod"]
    assert test_room.exit("zapad") == {
        "label": "zapad",
        "room_id": "2"
    }

    print("room module test OK")

if __name__ == '__main__':
    test()