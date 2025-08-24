import click
from .config import load_config, save_config
from .query import run_query

@click.group()
def main():
    """HumAPI CLI – Human Friendly APIs"""
    pass

@main.command()
@click.option("--token", prompt=True, hide_input=True, help="Your API token")
def connect(token):
    """Store API token in config"""
    config = load_config()
    config["token"] = token
    save_config(config)
    click.echo("✅ Token saved successfully!")

@main.command()
@click.argument("q", nargs=-1)
def query(q):
    """Run a human-friendly API query"""
    query_str = " ".join(q)
    config = load_config()
    token = config.get("token")

    if not token:
        click.echo("❌ No token found. Run `humapi connect` first.")
        return

    response = run_query(query_str, token)
    click.echo(f"🔍 Query: {query_str}")
    click.echo(f"📡 Response: {response}")

if __name__ == "__main__":
    main()
