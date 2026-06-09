import os

SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-change-in-production")
DEBUG = os.environ.get("DEBUG", "true").lower() == "true"
DATABASE_PATH = os.environ.get("DATABASE_PATH", "loja.db")
HOST = os.environ.get("HOST", "0.0.0.0")
PORT = int(os.environ.get("PORT", "5000"))

VALID_CATEGORIES = ["informatica", "moveis", "vestuario", "geral", "eletronicos", "livros"]
VALID_ORDER_STATUSES = ["pendente", "aprovado", "enviado", "entregue", "cancelado"]

TIER_GOLD = 10000
TIER_SILVER = 5000
TIER_BRONZE = 1000
DISCOUNT_GOLD = 0.10
DISCOUNT_SILVER = 0.05
DISCOUNT_BRONZE = 0.02
