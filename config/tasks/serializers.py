from rest_framework import serializers
from .models import Task
from datetime import date

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        exclude = ('owner',)

    def validate_title(self, value):
        if not value:
            raise serializers.ValidationError("Title пустой")
        return value

    def validate_description(self, value):
        if len(value) < 10:
            raise serializers.ValidationError("Минимум 10 символов")
        return value

    def validate_deadline(self, value):
        if value < date.today():
            raise serializers.ValidationError("Deadline в прошлом")
        return value
