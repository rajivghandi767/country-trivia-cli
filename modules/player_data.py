from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Player:
    name: str
    score: int = 0


class Scoreboard:
    def __init__(self) -> None:
        self.players: dict[str, Player] = {}

    def add_player(self, name: str, player: Player) -> None:
        self.players[name] = player

    def add_score(self, name: str, points: int) -> None:
        self.players[name].score += points

    def get_total_score(self) -> int:
        return sum(player.score for player in self.players.values())

    def get_player_score(self, name: str) -> int:
        return self.players[name].score
