from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
data_dir = PROJECT_DIR / "data"

operating_systems = ["High_Sierra", "Monterey"]

for system in operating_systems:
    folder = data_dir / system

    print(f"\n{'=' * 45}")
    print(system)
    print("=" * 45)

    for file in sorted(folder.iterdir()):
        if file.is_file():
            print(f"\nFile: {file.name}")

            content = file.read_text(errors="replace")
            print(content[:500])

            if len(content) > 500:
                print("\n... (remaining content omitted)")