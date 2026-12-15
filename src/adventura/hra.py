from adventura.player import Player
from adventura.room import Room

class Hra:
    def __init__(self, player, rooms):
        self._player = player
        self._rooms = rooms

    @classmethod
    def from_dict(cls, data):
        player = Player.from_dict(data['player'])
        rooms = {room["room_id"]: Room.from_dict(room) for room in data['rooms']}
        return cls(player, rooms)

    def active_room(self):
        return self._rooms[self.player.room_id]

    def game_over(self):
        room = self.active_room()
        return room.game_over

    def go(self, direction):
        room = self.active_room()
        exit = room.exit(direction)
        new_room_id = exit['room_id']
        self.player.room_id = new_room_id

    @property
    def player(self):
        return self._player

def test():
    test_hra = Hra.from_dict({"player": {"start_room_id": "1"},
                              "rooms": [{"room_id": "1",
                                         "label": "Čistinka",
                                         "desc": "Stojíš na kraji čistinky",
                                         "exits": [{
                                             "label": "zapad",
                                             "room_id": "2"
                                         }, {
                                             "label": "vychod",
                                             "room_id": "3"}]
                                         }]})
    assert test_hra.player.room_id == "1"
    assert test_hra.active_room().label == "Čistinka"
    assert test_hra.active_room().exits == ["zapad", "vychod"]
    test_hra.go("zapad")
    assert test_hra.player.room_id == "2"
    print("hra module test OK")

if __name__ == '__main__':
    test()
    