from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response

from django.utils import timezone
from datetime import timedelta

from .models import RVM
from .serializers import RVMSerializer


class ActiveRVMListView(APIView):

    def get(self, request):
        querySet = RVM.objects.filter(status='active')

        hours = request.query_params.get('within_hours')

        if hours:
            try:
                hours = int(hours)
                time_limit = timezone.now() - timedelta(hours=hours)
                querySet = querySet.filter(last_usage__gte=time_limit)
            except ValueError:
                pass 

        querySet = querySet.order_by('-last_usage')

        serializer = RVMSerializer(querySet, many=True)
        return Response(serializer.data)
