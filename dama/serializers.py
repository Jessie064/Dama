from rest_framework import serializers
from .models import Game, Player
import json

class GameSerializer(serializers.ModelSerializer):
    board = serializers.SerializerMethodField()

    class Meta:
        model = Game
        fields = ['game_id', 'board', 'turn', 'status']

    def get_board(self, obj):
        return json.loads(obj.board)

class PlayerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Player
        fields = ['id', 'name', 'color', 'game']
