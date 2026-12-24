from .user import user_bp
from .detail import detail_bp
from .match import match_bp

# Blueprintをリストとしてまとめる
blueprints = [
  user_bp,
  detail_bp,
  match_bp,
]