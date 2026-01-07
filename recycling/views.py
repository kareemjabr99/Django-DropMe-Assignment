from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from django.utils import timezone

from .models import RecyclingActivity
from .serializers import DepositSerializer
from machines.models import RVM

from django.db.models import Sum


class DepositView(APIView):

    def post(self, request):
        serializer = DepositSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        rvm = serializer.validated_data['rvm']
        if rvm.status != 'active':
            return Response(
                {"error": "This machine is currently inactive."},
                status=status.HTTP_400_BAD_REQUEST
            )

        weight = serializer.validated_data['weight_grams']
        material = serializer.validated_data['material_type']

        
        weight_kg = weight / 1000

        if material == 'plastic':
            points = int(weight_kg * 1)
        elif material == 'metal':
            points = int(weight_kg * 3)
        else: 
            points = int(weight_kg * 2)

        activity = RecyclingActivity.objects.create(
            user=request.user,
            rvm=rvm,
            weight_grams=weight,
            material_type=material,
            points_awarded=points,
        )

        rvm.last_usage = timezone.now()
        rvm.save(update_fields=['last_usage'])

        return Response(
            {
                "message": "Deposit recorded successfully",
                "activity_id": activity.id,
                "rvm_location": rvm.location,
                "points_awarded": points
            },
            status=status.HTTP_201_CREATED
        )

class UserSummaryView(APIView):

    def get(self, request):
        stats = RecyclingActivity.objects.filter(user=request.user).aggregate(
            total_weight=Sum('weight_grams'),
            total_points=Sum('points_awarded'),
        )

        return Response({
            "total_weight_grams": stats['total_weight'] or 0,
            "total_points": stats['total_points'] or 0,
        })