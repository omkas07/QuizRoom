from rest_framework import serializers
from .models import UserModel

class CustomUserCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = UserModel
        fields = ('id', 'username', 'email', 'password', 'bio', 'phone', 'birth_date')

    def create(self, validated_data):
        user = UserModel.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password'],

            bio=validated_data.get('bio', ''),
            phone=validated_data.get('phone', ''),
            birth_date=validated_data.get('birth_date', None)  
        )
        return user
