import yaml
import pathlib
from jinja2 import Environment, FileSystemLoader

# This tells Python exactly where to find your 'templates' folder
TEMPLATE_DIR = pathlib.Path(__file__).parent.parent / "templates"

def load_config(config_path: str) -> dict:
    """Opens a YAML file and converts it into a Python dictionary."""
    with open(config_path) as f:
        return yaml.safe_load(f)

def render_template(template_name: str, context: dict) -> str:
    """Takes a template file and fills in the blanks using our YAML data."""
    env = Environment(loader=FileSystemLoader(str(TEMPLATE_DIR)), trim_blocks=True)
    tmpl = env.get_template(template_name)
    return tmpl.render(**context)

def build_commands(config: dict) -> list:
    """Orchestrates the rendering process and returns a flat list of CLI commands."""
    commands = []
    
    # We map our template file to the key name we used inside configs/site_a.yaml
    sections = [
        ("interface.j2", ["interfaces"]),
    ]
    
    for template, keys in sections:
        # Check if the YAML file actually contains 'interfaces' data
        if any(k in config for k in keys):
            rendered = render_template(template, config)
            # Split the giant text block into individual command lines and clean up empty lines
            commands.extend(
                line for line in rendered.splitlines() if line.strip()
            )
            
    return commands
