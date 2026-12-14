from rest_framework import serializers
from .models import StudentEntity

class StudentEntitySerialzer(serializers.ModelSerializer):

    class Meta:
        model = StudentEntity
        fields = '__all__'