from rest_framework import serializers
from . models import *
from django.contrib.auth import password_validation


class RegisterSerializer(serializers.ModelSerializer):
    Role_Choices = [
        ('teacher', 'Teacher'),
        ('student', 'Student')
    ]
    username = serializers.CharField(required=True)
    email = serializers.EmailField(required=True)
    password = serializers.CharField(write_only=True, required=True)
    confirm_password = serializers.CharField(write_only=True, required=True)
    role = serializers.ChoiceField(required=True, choices=Role_Choices)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'confirm_password', 'role']

    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')
        confirm_password = attrs.get('confirm_password')

        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError("Email Already Exists")
        
        if password != confirm_password:
            raise serializers.ValidationError("Password IS Not Same")
        
        if not email.endswith("@gmail.com"):
            raise serializers.ValidationError("Password Must Ve Ends With @gmail.com")
        
        return attrs
    
    def create(self, validated_data):
        password = validated_data.pop('password')
        validated_data.pop('confirm_password')

        user = User.objects.create_user(**validated_data, password=password)
        user.save()
        return user

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'role', 'is_staff', 'is_active']


class PasswordChangeSerializer(serializers.Serializer):
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required = True)
    confirm_password = serializers.CharField(required = True)

    def validate(self, data):
        user = self.context['request'].user

        if data['new_password'] != data['confirm_password']:
            raise serializers.ValidationError("Password will Not Same")
        
        return data
    
    def validate_password(self, value):
        password_validation.validate_password(value)
        return value
    