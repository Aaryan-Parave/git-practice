from django.shortcuts import render
from rest_framework import viewsets
from .models import StudentEntity
from .serializers import StudentEntitySerialzer
# Create your views here.

class StudentViewSet(viewsets.ModelViewSet):

    queryset = StudentEntity.objects.all()
    serializer_class = StudentEntitySerialzer