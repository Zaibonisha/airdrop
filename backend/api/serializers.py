from rest_framework import serializers
from django.contrib.auth.models import User
from .models import SmartAlert, APIKey, EventLog, DemoEvent


class DemoEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = DemoEvent
        fields = "__all__"

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email"]


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["username", "email", "password"]

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            password=validated_data["password"]
        )
        return user


class SmartAlertSerializer(serializers.ModelSerializer):
    class Meta:
        model = SmartAlert
        fields = "__all__"


class APIKeySerializer(serializers.ModelSerializer):
    class Meta:
        model = APIKey
        fields = "__all__"


class EventLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventLog
        fields = "__all__"
