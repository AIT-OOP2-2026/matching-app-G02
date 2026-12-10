from .user import user_bp
from .detail import detail_bp
from .product import product_bp
from .order import order_bp

# Blueprintをリストとしてまとめる
blueprints = [
  user_bp,
  detail_bp,
  product_bp,
  order_bp
]