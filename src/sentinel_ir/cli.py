import typer

# Python 3.11+: tomllib is built-in; for 3.9/3.10 use tomli as fallback
try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib  # pip install tomli

from .config import Settings
from .engine import run

app = typer.Typer(add_completion=False, help="SentinelIR CLI")

@app.command("run-engine")
def cmd_run_engine(
    config: str = typer.Option("config.example.toml", "--config", "-c", help="Path to TOML config"),
):
    """Start the engine loop: subscribe to traffic, detect DDoS, publish intel."""
    with open(config, "rb") as f:
        cfg = tomllib.load(f)
    settings = Settings(**cfg)
    run(settings)

def main():
    # Entrypoint for console script
    app()
