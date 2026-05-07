from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth.hashers import check_password, make_password
from .models import User
from .serializers import UserSerializer, UserRegisterSerializer


# 注册接口（密码已由 serializer 自动哈希）
class RegisterView(APIView):
    def post(self, request):
        print("Register request data:", request.data)  # 调试用，打印前端传的数据
        serializer = UserRegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            # 注册成功同时生成 Token
            user.generate_token()
            return Response({"message": "注册成功", "id": user.id}, status=status.HTTP_201_CREATED)
        else:
            # 打印错误信息，方便调试
            print("Register errors:", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# 登录接口（验证哈希密码，返回 Token）
class LoginView(APIView):
    def post(self, request):
        print("Login request data:", request.data)
        username = request.data.get("username")
        password = request.data.get("password")

        if not username or not password:
            return Response({"error": "缺少用户名或密码"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            return Response({"error": "用户不存在"}, status=status.HTTP_400_BAD_REQUEST)

        # 验证密码（兼容新旧密码）
        # 新密码已哈希，旧密码可能是明文（开发阶段）
        if check_password(password, user.password) or user.password == password:
            # 如果是明文密码，自动升级为哈希
            if user.password == password:
                user.password = make_password(password)
                user.save(update_fields=['password'])

            # 生成或返回已有 Token
            if not user.token:
                user.generate_token()
            serializer = UserSerializer(user)
            return Response({
                "user": serializer.data,
                "token": user.token
            }, status=status.HTTP_200_OK)
        else:
            return Response({"error": "密码错误"}, status=status.HTTP_400_BAD_REQUEST)
