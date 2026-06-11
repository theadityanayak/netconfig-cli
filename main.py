import click
from rich.console import Console
from rich.table import Table
from netconfig.deployer import deploy

console = Console()

@click.group()
def cli():
    """🔧 NetConfig — Your Automated Cisco Network Manager"""
    pass

@cli.command()
@click.option("--inventory", "-i", default="inventory/devices.yaml", help="Path to devices file")
@click.option("--config", "-c", required=True, help="Path to your blueprint YAML")
@click.option("--dry-run", "-d", is_flag=True, help="See what happens without actually pushing changes")
def push(inventory, config, dry_run):
    """Push a configuration to your network."""
    if dry_run:
        console.print("\n[bold yellow]⚠ DRY RUN — Pretending to push commands[/]\n")
    else:
        console.print("\n[bold red]🚀 LIVE PUSH — Connecting to physical network[/]\n")
        
    console.print(f"[cyan]📋 Reading Inventory:[/] {inventory}")
    console.print(f"[cyan]📄 Translating Blueprint:[/] {config}\n")
    
    # Run the manager!
    results, commands = deploy(inventory, config, dry_run)
    
    # Show the commands it generated
    console.print("[bold]Generated Cisco Commands:[/]")
    for cmd in commands:
        console.print(f"  [dim]{cmd}[/]")
    console.print()
    
    # Build a beautiful results table
    table = Table(title="Deployment Results")
    table.add_column("Device", style="cyan")
    table.add_column("Status", style="bold")
    table.add_column("Details")
    
    for r in results:
        status_color = "green" if r["status"] in ["success", "dry-run"] else "red"
        detail = r["error"] or "Success! (Config Saved)"
        table.add_row(r["device"], f"[{status_color}]{r['status']}[/]", detail)
        
    console.print(table)

if __name__ == "__main__":
    cli()
