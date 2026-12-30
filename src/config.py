import os
from dotenv import load_dotenv

load_dotenv()

config : dict[str, any] = {
    "DEBUG" :  bool(os.getenv("DEBUG")),
    "VERSION" : float(os.getenv("VERSION")),
    "UNIT_TEST": str(os.getenv("UNIT_TEST")),
    "DB_FILE": str(os.getenv("DB_FILE")),
    "SECRET_KEY": str(os.getenv("SECRET_KEY"))
}