import os

# Tests use their own database file, never the development one.
os.environ.setdefault("DATABASE_URL", "sqlite:///./test.db")
