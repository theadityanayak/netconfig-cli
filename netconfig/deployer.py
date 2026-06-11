import yaml
from concurrent.futures import ThreadPoolExecutor, as_completed
from netconfig.connector import push_config
from netconfig.renderer import load_config, build_commands

def load_inventory(inventory_path: str) -> list:
    """Reads your list of devices."""
    with open(inventory_path) as f:
        return yaml.safe_load(f)["devices"]

def deploy(inventory_path: str, config_path: str, dry_run=False):
    """The manager that organizes the translation and the network pushing."""
    # 1. Get the list of routers
    devices = load_inventory(inventory_path)
    
    # 2. Get the blueprint and translate it to Cisco commands
    config = load_config(config_path)
    commands = build_commands(config)
    
    results = []
    
    # 3. Connect to multiple routers at the exact same time!
    with ThreadPoolExecutor(max_workers=5) as pool:
        futures = []
        for dev in devices:
            # Tell the pool to run 'push_config' for each device
            task = pool.submit(push_config, dev, commands, dry_run)
            futures.append(task)
            
        for future in as_completed(futures):
            results.append(future.result())
            
    return results, commands
