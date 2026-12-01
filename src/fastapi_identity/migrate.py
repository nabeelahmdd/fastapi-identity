"""Run the migrations bundled inside the installed wheel."""

import argparse
from pathlib import Path

from alembic import command
from alembic.config import Config


def migration_config() -> Config:
    config = Config()
    config.set_main_option(
        "script_location", str(Path(__file__).resolve().parent / "migrations")
    )
    return config


def main() -> None:
    parser = argparse.ArgumentParser(description="FastAPI Identity migrations")
    parser.add_argument("action", choices=["upgrade", "check", "current", "downgrade"])
    parser.add_argument("revision", nargs="?", default="head")
    args = parser.parse_args()
    config = migration_config()
    if args.action == "upgrade":
        command.upgrade(config, args.revision)
    elif args.action == "check":
        command.check(config)
    elif args.action == "current":
        command.current(config)
    else:
        if args.revision == "head":
            parser.error("Downgrade requires an explicit revision")
        command.downgrade(config, args.revision)


if __name__ == "__main__":
    main()
