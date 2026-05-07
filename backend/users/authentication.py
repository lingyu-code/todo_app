from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from .models import User


class UserTokenAuthentication(BaseAuthentication):
    """自定义 Token 认证（用 User 模型的 token 字段验证）"""

    def authenticate(self, request):
        auth_header = request.META.get('HTTP_AUTHORIZATION', '')
        path = request.get_full_path()
        print(f"[Auth Debug] path={path}, auth_header={auth_header[:50] if auth_header else 'None'}")

        if not auth_header.startswith('Bearer '):
            print("[Auth Debug] No Bearer token, skipping auth")
            return None  # 交给其他认证类

        token = auth_header.split(' ')[1]
        print(f"[Auth Debug] Extracted token: {token[:20]}...")

        try:
            user = User.objects.get(token=token)
            print(f"[Auth Debug] Authenticated as: {user.username}")
            return (user, token)
        except User.DoesNotExist:
            # ⚠️ 不抛异常，直接返回 None，让 public 接口正常工作
            # 受保护接口由 IsAuthenticated 权限类拦截
            print(f"[Auth Debug] Token not found in DB, returning anonymous user")
            return None
