from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Player
from .serializers import PlayerSerializer

class InsertPlayerView(APIView):
    def post(self, request):
        serializer = PlayerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

    def put(self, request):
        print("In PUT Method")
        jersey_no = request.data.get('jersey_no')

        if not jersey_no:
            return Response({"error": "Jersey number is required to update player."}, status=400)

        try:
            player = Player.objects.get(jersey_no=jersey_no)
            serializer = PlayerSerializer(player, data=request.data)

            if serializer.is_valid():
                serializer.save()
                return Response({"message": "Player Data updated successfully!"}, status=200)
            return Response(serializer.errors, status=400)

        except Player.DoesNotExist:
            return Response({"error": "Player not found"}, status=404)
        except Exception as e:
            return Response({"error": str(e)}, status=500)
    

    def patch(self, request):
        print("In PATCH Method")
        jersey_no = request.data.get('jersey_no')

        if not jersey_no:
            return Response({"error": "Jersey number is required to update player."}, status=400)

        try:
            player = Player.objects.get(jersey_no=jersey_no)
            serializer = PlayerSerializer(player, data=request.data, partial=True)

            if serializer.is_valid():
                serializer.save()
                return Response({"message": "Player Data updated successfully!"}, status=200)
            return Response(serializer.errors, status=400)

        except Player.DoesNotExist:
            return Response({"error": "Player not found"}, status=404)
        except Exception as e:
            return Response({"error": str(e)}, status=500)


class AllPlayersView(APIView):
    def get(self, request):
        players = Player.objects.all()
        serializer = PlayerSerializer(players, many=True)
        return Response(serializer.data)

class SinglePlayerView(APIView):
    def get(self, request, jersey_no):
        try:
            player = Player.objects.get(jersey_no=jersey_no)
            serializer = PlayerSerializer(player)
            return Response(serializer.data)
        except Exception as e:
            return Response({"error": str(e)}, status=404)

class BatsmenView(APIView):
    def get(self, request):
        batsmen = Player.objects.filter(runs__gt=0, wickets=0)
        serializer = PlayerSerializer(batsmen, many=True)
        return Response(serializer.data)

class BowlersView(APIView):
    def get(self, request):
        bowlers = Player.objects.filter(wickets__gt=0, runs__lt=50)
        serializer = PlayerSerializer(bowlers, many=True)
        return Response(serializer.data)


class DeletePlayerView(APIView):
    def delete(self, request, jersey_no=None):
        print("In DELETE Method")
        if jersey_no is not None:
            try:
                player = Player.objects.get(jersey_no=jersey_no)
                player.delete()
                return Response({"message": "Player deleted successfully"}, status=204)
            except Exception as e:
                return Response({"error": str(e)}, status=404)
        else:
            return Response({"error": "Jersey number not provided in URL"}, status=400)
