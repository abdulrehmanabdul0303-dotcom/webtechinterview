from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

class RegisterSerializer(serializers.ModelSerializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ["id", "first_name", "last_name", "email", "password"]

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError("Email already exists.")
        return value

    def validate_password(self, value):
        # Django built-in strong validation (uses AUTH_PASSWORD_VALIDATORS)
        validate_password(value)
        return value

    def create(self, validated_data):
        # Use email as username to keep it simple and consistent
        email = validated_data["email"].lower()
        user = User(
            username=email,
            first_name=validated_data.get("first_name", ""),
            last_name=validated_data.get("last_name", ""),
            email=email,
        )
        user.set_password(validated_data["password"])  # secure hash
        user.save()
        return user
