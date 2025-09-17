from rest_framework import generics, status
from rest_framework.response import Response
from django.shortcuts import get_object_or_404, render
from .models import Game, Player
from .serializers import GameSerializer, PlayerSerializer
import json, uuid
from rest_framework.views import APIView

class CreateGameView(generics.CreateAPIView):
    serializer_class = GameSerializer

    def create(self, request, *args, **kwargs):
        game_id = str(uuid.uuid4())
        game = Game.objects.create(game_id=game_id)
        return Response(GameSerializer(game).data, status=status.HTTP_201_CREATED)

class JoinGameView(generics.CreateAPIView):
    serializer_class = PlayerSerializer

    def create(self, request, *args, **kwargs):
        game = get_object_or_404(Game, game_id=kwargs['game_id'])
        if game.players.count() >= 2:
            return Response({"error": "Game full"}, status=400)

        color = "W" if game.players.count() == 0 else "B"
        player = Player.objects.create(
            name=request.data.get("name", "Player"),
            color=color,
            game=game
        )
        game.status = "ongoing"
        game.save()
        return Response(PlayerSerializer(player).data, status=201)

class GameStateView(generics.RetrieveAPIView):
    serializer_class = GameSerializer
    lookup_field = "game_id"
    queryset = Game.objects.all()

class MakeMoveView(APIView):
    def post(self, request, game_id):
        game = get_object_or_404(Game, game_id=game_id)
        board = json.loads(game.board)

        move = request.data  # { "from": [r1,c1], "to": [r2,c2] }
        try:
            x1, y1 = move["from"]
            x2, y2 = move["to"]
        except Exception:
            return Response({"error": "Invalid move payload"}, status=400)

        piece = board[x1][y1]
        if not piece:
            return Response({"error": "No piece at from-position"}, status=400)

        # Simple move (no rules yet)
        board[x2][y2] = piece
        board[x1][y1] = ""

        game.board = json.dumps(board)
        game.turn = "B" if game.turn == "W" else "W"
        game.save()

        return Response(GameSerializer(game).data)
    
from django.shortcuts import render

def index(request):
    return render(request, 'dama/index.html')

