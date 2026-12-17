from .user import user_bp
from .detail import detail_bp
from .match import match_bp
from .dashboard import dashboard_bp

# Blueprintをリストとしてまとめる
blueprints = [
  user_bp,
  detail_bp,
  match_bp,
  dashboard_bp,
]