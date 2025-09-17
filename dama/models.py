from django.db import models
import json

def default_board():
    # Initial 8x8 Filipino Dama board setup
    board = [["" for _ in range(8)] for _ in range(8)]
    for row in range(3):
        for col in range(8):
            if (row + col) % 2 == 1:
                board[row][col] = "B"  # Black
    for row in range(5, 8):
        for col in range(8):
            if (row + col) % 2 == 1:
                board[row][col] = "W"  # White
    return json.dumps(board)

class Game(models.Model):
    game_id = models.CharField(max_length=50, unique=True)
    board = models.TextField(default=default_board)  # JSON string
    turn = models.CharField(max_length=5, default="W")  # W or B
    status = models.CharField(max_length=20, default="waiting")

    def __str__(self):
        return f"Game {self.game_id} ({self.status})"

class Player(models.Model):
    name = models.CharField(max_length=100)
    color = models.CharField(max_length=5)  # W or B
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name="players")

    def __str__(self):
        return f"{self.name} ({self.color})"
