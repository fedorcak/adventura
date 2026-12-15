class Player:
    def __init__(self, start_room_id):
        self._room_id = start_room_id

    @classmethod
    def from_dict(cls, data):
        return cls(**data)

    @property
    def room_id(self):
        return self._room_id

    @room_id.setter
    def room_id(self, room_id):
        self._room_id = room_id

def test():
    test_player = Player.from_dict({"start_room_id": 1})
    test_player.room_id = 2
    assert test_player.room_id == 2
    print("player module test OK")

if __name__ == '__main__':
    test()