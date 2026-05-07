import uuid
from django.db import models

class User(models.Model):
    id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=128)  # 存储加密后的密码
    email = models.EmailField(max_length=100, unique=True)
    token = models.CharField(max_length=255, blank=True, null=True)

    # DRF 需要此属性判断用户是否已认证
    @property
    def is_authenticated(self):
        return True

    def __str__(self):
        return self.username

    def generate_token(self):
        """生成并保存一个新的 token"""
        import hashlib, time
        raw = f"{self.id}-{self.username}-{time.time()}-{uuid.uuid4()}"
        self.token = hashlib.sha256(raw.encode()).hexdigest()
        self.save(update_fields=['token'])
        return self.token
