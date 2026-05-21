import os

# Mengambil password dari environment variable (simulasi)
db_pass = os.environ.get("DB_PASSWORD", "default_pass")
print(f"Password yang terdeteksi: {db_pass}")