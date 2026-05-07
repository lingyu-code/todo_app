from rest_framework import viewsets, permissions
from .models import Todo
from .serializers import TodoSerializer

class TodoViewSet(viewsets.ModelViewSet):
    serializer_class = TodoSerializer
    permission_classes = [permissions.IsAuthenticated]  # 必须登录才能访问

    def get_queryset(self):
        # 只返回当前登录用户的任务
        return Todo.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        # 自动绑定当前登录用户
        serializer.save(user=self.request.user)
