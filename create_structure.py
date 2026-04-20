from pathlib import Path

# Корень проекта — папка, где лежит этот скрипт
BASE_DIR = Path(__file__).resolve().parent

folders = [
    "app",
    "app/handlers",
    "app/keyboards",
    "app/database",
    "app/database/models",
    "app/services",
    "app/states",
    "app/utils",
]

files = {
    "app/__init__.py": "",
    "app/handlers/__init__.py": "",
    "app/keyboards/__init__.py": "",
    "app/database/__init__.py": "",
    "app/database/models/__init__.py": "",
    "app/services/__init__.py": "",
    "app/states/__init__.py": "",
    "app/utils/__init__.py": "",

    "app/config.py": "",
    "app/bot.py": "",
    "app/main.py": "",

    "app/handlers/start.py": "",
    "app/handlers/help.py": "",
    "app/handlers/menu.py": "",
    "app/handlers/nearby.py": "",
    "app/handlers/routes.py": "",
    "app/handlers/visits.py": "",
    "app/handlers/recommend.py": "",
    "app/handlers/support.py": "",
    "app/handlers/admin.py": "",

    "app/keyboards/main_menu.py": "",
    "app/keyboards/location.py": "",
    "app/keyboards/nearby.py": "",
    "app/keyboards/routes.py": "",
    "app/keyboards/admin.py": "",

    "app/database/base.py": "",
    "app/database/session.py": "",

    "app/database/models/user.py": "",
    "app/database/models/category.py": "",
    "app/database/models/place.py": "",
    "app/database/models/route.py": "",
    "app/database/models/route_point.py": "",
    "app/database/models/visit.py": "",
    "app/database/models/preference.py": "",

    "app/services/user_service.py": "",
    "app/services/places_service.py": "",
    "app/services/routes_service.py": "",
    "app/services/visits_service.py": "",
    "app/services/recommend_service.py": "",
    "app/services/support_service.py": "",

    "app/states/nearby_state.py": "",
    "app/states/support_state.py": "",
    "app/states/admin_state.py": "",

    "app/utils/formatters.py": "",
    "app/utils/distance.py": "",
    "app/utils/validators.py": "",

    ".env": "BOT_TOKEN=\nDATABASE_URL=\nADMIN_IDS=\n",
    "requirements.txt": "",
    "README.md": "# TravelMateBot\n",
    ".gitignore": (
        "venv/\n"
        "__pycache__/\n"
        "*.pyc\n"
        ".env\n"
        ".idea/\n"
        ".DS_Store\n"
    ),
}


def create_project_structure():
    for folder in folders:
        path = BASE_DIR / folder
        path.mkdir(parents=True, exist_ok=True)
        print(f"[DIR]  {path}")

    for file_path, content in files.items():
        path = BASE_DIR / file_path
        path.parent.mkdir(parents=True, exist_ok=True)

        if not path.exists():
            path.write_text(content, encoding="utf-8")
            print(f"[FILE] {path}")
        else:
            print(f"[SKIP] {path} already exists")


if __name__ == "__main__":
    create_project_structure()
    print("\nСтруктура проекта создана.")