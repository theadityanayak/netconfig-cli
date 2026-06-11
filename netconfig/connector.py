from netmiko import ConnectHandler, NetmikoTimeoutException, NetmikoAuthenticationException

def connect(device: dict):
    """Packages your inventory data and establishes an SSH connection."""
    params = {
        "device_type": device["device_type"],
        "host": device["hostname"],
        "username": device["username"],
        "password": device["password"],
        "port": device.get("port", 22),
    }
    return ConnectHandler(**params)

def push_config(device: dict, commands: list, dry_run=False) -> dict:
    """Logs into the device, pushes the commands, and saves the configuration."""
    alias = device.get("alias", device["hostname"])
    result = {"device": alias, "status": None, "output": "", "error": None}

    # If it's a dry run, we don't connect. We just pretend and return the commands.
    if dry_run:
        result["status"] = "dry-run"
        result["output"] = "\n".join(commands)
        return result

    try:
        # Establish the live connection
        with connect(device) as conn:
            # Send all the generated Cisco commands at once
            output = conn.send_config_set(commands)
            
            # This is the equivalent of typing 'write memory' on a Cisco router
            conn.save_config() 
            
            result["status"] = "success"
            result["output"] = output
            
    except NetmikoAuthenticationException:
        result["status"] = "auth-error"
        result["error"] = "Login failed. Check if your Sandbox password changed!"
    except NetmikoTimeoutException:
        result["status"] = "timeout"
        result["error"] = "Connection timed out. Check if your Sandbox is still active!"
    except Exception as e:
        result["status"] = "error"
        result["error"] = str(e)

    return result
