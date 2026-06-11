NETCONFIG CLI 

WHAT IS THIS?
I built NetConfig because manually configuring network devices line-by-line simply does not scale. This is a Python CLI tool that brings Infrastructure as Code (IaC) to Cisco networks.

The idea is simple: instead of logging into routers and typing commands one by one, you define your ideal network state in a readable YAML file. NetConfig reads your intent, generates the exact Cisco IOS commands required, and automatically deploys them over SSH. 

WHAT MAKES IT SPECIAL
- Declarative Approach: It completely separates the "what" from the "how". You write the YAML data, and the Jinja2 templates handle the logic of generating the proper syntax.
- Built for Speed: Waiting for sequential SSH connections is slow. I used Python's ThreadPoolExecutor so the tool can push configurations to multiple physical or virtual devices concurrently.
- The Dry-Run Safety Net: Nobody wants to accidentally break a network. You can run the tool in dry-run mode to see exactly what commands will be executed before they actually touch the hardware.
- Clean Error Handling: If a router drops offline or a password rotates, the tool catches the error gracefully and gives you a clean, readable status table instead of crashing.

HOW I BUILT IT
- Core Scripting: Python 3
- Network Connection: Netmiko 
- Data & Translation: PyYAML, Jinja2
- Terminal UI: Click, Rich - to automatically transform plain, difficult-to-read command-line interface (CLI) help messages into visually appealing, color-coded, and organized documentation with minimal code changes
- Tested On: Cisco DevNet Always-On Sandboxes (Catalyst 9000 / IOS XE)

HOW TO USE IT

1. Test it safely (Dry Run)
Preview the generated templates without touching the live network:
python3 main.py push -c configs/site_a.yaml --dry-run

2. Push to live infrastructure
Execute the commands across all targeted devices simultaneously:
python3 main.py push -c configs/site_a.yaml

---------------------------------------------------------
Built to bridge the gap between software engineering and physical hardware infrastructure.
