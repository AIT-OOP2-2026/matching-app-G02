from .user import user_bp
from .detail import detail_bp

# Blueprintをリストとしてまとめる
blueprints = [
  user_bp,
  detail_bp,
]