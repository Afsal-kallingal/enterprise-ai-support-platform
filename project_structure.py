from pathlib import Path

root = Path.cwd()

directories = [
    root / "app",
    root / "app" / "agents",
    root / "app" / "services",
    root / "app" / "static",
    root / "app" / "templates",
    root / "apps",
    root / "apps" / "agents",
    root / "apps" / "services",
    root / "apps" / "static",
    root / "apps" / "templates",
    root / "data",
    root / "docs",
    root / "rails",
    root / "scripts",
    root / "tests",
]

files = [
    ".env",
    "app/agents/workflow.py",
    "app/config.py",
    "app/db.py",
    "app/main.py",
    "app/services/aws_client.py",
    "app/services/facts.py",
    "app/services/guardrails.py",
    "app/services/llm.py",
    "app/services/memory.py",
    "app/static/app.js",
    "app/static/style.css",
    "app/templates/index.html",
    "app/__init__.py",
    "data/orders.json",
    "data/policies.json",
    "rails/config.yml",
    "rails/rails.co",
]


def main():
    created_dirs = 0
    created_files = 0
    existing_files = 0

    for folder in directories:
        if not folder.exists():
            folder.mkdir(parents=True, exist_ok=True)
            created_dirs += 1

    for relative_file in files:
        file_path = root / relative_file
        file_path.parent.mkdir(parents=True, exist_ok=True)

        try:
            file_path.touch(exist_ok=False)
        except FileExistsError:
            if not file_path.is_file():
                raise
            existing_files += 1
        else:
            created_files += 1

    print("\nProject structure created in the CURRENT folder.")
    print(f"Root: {root.resolve()}")
    print(f"New folders: {created_dirs}")
    print(f"New empty files: {created_files}")
    print(f"Existing files left unchanged: {existing_files}")
    print("\nNo extra enterprise_multi_agent folder was created.")
    print("Empty placeholders do not contain the original project code.")
    print("If .env was newly created, add your credentials manually.")


if __name__ == "__main__":
    main()