from rest_framework import serializers
from .models import Todo

class TodoSerializer(serializers.ModelSerializer):
    # 展示用户的用户名而不是 ID
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Todo
        fields = ['id', 'user', 'title', 'description', 'deadline', 'status']
