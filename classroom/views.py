from django.shortcuts import render
from django.http import JsonResponse
from classroom.storage import ROOMS, BOOKINGS

from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiExample
from drf_spectacular.types import OpenApiTypes
from rest_framework.views import APIView
from rest_framework.response import Response
# Create your views here.

def add_room(request):
    room_id = request.GET.get("id")
    name = request.GET.get("name")
    capacity = request.GET.get("capacity")

    ROOMS[room_id] = {"name": name, "capacity": capacity}
    return JsonResponse({"status": "room added", "rooms": ROOMS})


class AddRoomView(APIView):
    @extend_schema(
        summary="add a room into our database",
        description="add a room",
        tags=["ADD Room"],
    )
    def post(self, request):
        room_id = request.data.get("id")
        name = request.data.get("name")
        capacity = request.data.get("capacity")
        ROOMS[room_id] = {"name": name, "capacity": capacity}

        return JsonResponse({"status": "room added", "rooms": ROOMS})
    
    def get(self, request):
        return JsonResponse({"rooms": ROOMS})


