import requests
from rich.console import Console
from rich.table import Table
from rich.json import JSON

console = Console()

def run_query(query_str, token):
    """
    Convert a human-friendly query into a GitHub API call and format output nicely
    """
    headers = {"Authorization": f"Bearer {token}"}

    if "repos" in query_str.lower():
        url = "https://api.github.com/user/repos"
        response = requests.get(url, headers=headers)
        data = response.json()

        # Create a table for repos
        table = Table(title="📂 Your GitHub Repositories")
        table.add_column("Name", style="cyan", no_wrap=True)
        table.add_column("Visibility", style="magenta")
        table.add_column("Stars", justify="right", style="yellow")

        for repo in data:
            table.add_row(repo["name"], "🔓 Public" if not repo["private"] else "🔒 Private", str(repo["stargazers_count"]))

        console.print(table)
        return None  # Already printed nicely

    elif "user" in query_str.lower():
        url = "https://api.github.com/user"
        response = requests.get(url, headers=headers)
        data = response.json()

        console.print(f"👤 [bold cyan]{data['login']}[/] ({data['name']})")
        console.print(f"📧 Email: {data.get('email', 'N/A')}")
        console.print(f"🌍 Location: {data.get('location', 'N/A')}")
        console.print(f"📦 Public Repos: {data['public_repos']}")
        console.print(f"👥 Followers: {data['followers']} | Following: {data['following']}")
        return None

    else:
        console.print("[red]❌ Query not recognized yet. Try 'get user' or 'get repos'.[/]")
        return None
