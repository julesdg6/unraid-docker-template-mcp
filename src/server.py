#!/usr/bin/env python3
"""
Unraid Docker Template MCP Server

Exposes tools for managing Unraid Docker container templates via MCP.
- Fixes missing WebUI links, icons, support URLs, and other metadata
- Installs new containers from CA catalog or custom XML
"""

import json
import os
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

# MCP SDK imports
try:
    from mcp.server import Server
    from mcp.server.stdio import stdio_server
    from mcp.types import Tool, TextContent
except ImportError:
    print("ERROR: mcp package not installed. Run: pip install mcp")
    exit(1)

# Unraid paths
TEMPLATES_DIR = Path("/boot/config/plugins/dockerMan/templates-user")
DOCKER_CONFIG = Path("/var/lib/docker/unraid-autostart")
CA_CATALOG = Path("/tmp/community.applications/tempFiles/templates_new.json")

app = Server("unraid-docker-template-mcp")


def load_ca_catalog() -> dict[str, Any]:
    """Load the Community Applications catalog."""
    try:
        with open(CA_CATALOG) as f:
            return json.load(f)
    except Exception:
        return {}


def build_docker_command(template: dict[str, Any], autostart: bool = False) -> str:
    """Build a docker run/create command from template data."""
    parts = ["docker"]
    
    if autostart:
        parts.append("run -d")
    else:
        parts.append("create")
    
    # Container name
    name = template.get("name", "")
    if name:
        parts.append(f"--name={name}")
    
    # Network
    network = template.get("network", "bridge")
    if network and network != "bridge":
        parts.append(f"--net={network}")
    
    # Ports
    for config in template.get("config", []):
        if config.get("type") == "port":
            host_port = config.get("value") or config.get("default", "")
            container_port = config.get("target", "")
            mode = config.get("mode", "tcp")
            if host_port and container_port:
                parts.append(f"-p {host_port}:{container_port}/{mode}")
    
    # Volumes
    for config in template.get("config", []):
        if config.get("type") == "path":
            host_path = config.get("value") or config.get("default", "")
            container_path = config.get("target", "")
            mode = config.get("mode", "rw")
            if host_path and container_path:
                parts.append(f"-v {host_path}:{container_path}:{mode}")
    
    # Environment variables
    for config in template.get("config", []):
        if config.get("type") == "variable":
            var_name = config.get("target", "")
            var_value = config.get("value") or config.get("default", "")
            if var_name:
                parts.append(f"-e {var_name}={var_value}")
    
    # Extra params
    extra_params = template.get("extra_params", "")
    if extra_params:
        parts.append(extra_params)
    
    # Repository (image)
    repository = template.get("repository", "")
    if repository:
        parts.append(repository)
    
    return " ".join(parts)


def execute_docker_command(cmd: str) -> tuple[bool, str]:
    """Execute a docker command and return (success, output)."""
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=300  # 5 minute timeout for image pulls
        )
        if result.returncode == 0:
            return True, result.stdout
        else:
            return False, result.stderr
    except subprocess.TimeoutExpired:
        return False, "Command timed out"
    except Exception as e:
        return False, str(e)


def create_template_xml(template: dict[str, Any]) -> str:
    """Generate a template XML from template data."""
    root = ET.Element("Container", version="2")
    
    # Basic fields
    for field in ["name", "repository", "network", "privileged", "support", 
                  "project", "overview", "category", "webui", "icon", 
                  "extra_params", "post_args"]:
        value = template.get(field, "")
        if value:
            elem = ET.SubElement(root, field.capitalize())
            elem.text = str(value)
    
    # Config elements
    for config in template.get("config", []):
        cfg_elem = ET.SubElement(root, "Config")
        cfg_elem.set("Name", config.get("name", ""))
        cfg_elem.set("Type", config.get("type", ""))
        cfg_elem.set("Target", config.get("target", ""))
        cfg_elem.set("Default", str(config.get("default", "")))
        cfg_elem.set("Mode", config.get("mode", ""))
        cfg_elem.set("Description", config.get("description", ""))
        if config.get("display"):
            cfg_elem.set("Display", config["display"])
        if config.get("required"):
            cfg_elem.set("Required", "true")
    
    return ET.tostring(root, encoding="unicode")


def save_template_xml(template: dict[str, Any], xml_content: str) -> Path:
    """Save template XML to the templates directory."""
    name = template.get("name", "unknown")
    filename = TEMPLATES_DIR / f"my-{name}.xml"
    filename.write_text(xml_content)
    return filename


def add_to_autostart(name: str):
    """Add container to autostart list."""
    try:
        with open(DOCKER_CONFIG, "a") as f:
            f.write(f"{name}\n")
    except Exception:
        pass


def parse_template(xml_path: Path) -> dict[str, Any]:
    """Parse a template XML file and return structured data."""
    try:
        tree = ET.parse(xml_path)
        root = tree.getroot()
        
        template = {
            "path": str(xml_path),
            "name": root.findtext("Name", ""),
            "repository": root.findtext("Repository", ""),
            "webui": root.findtext("WebUI", ""),
            "icon": root.findtext("Icon", ""),
            "support": root.findtext("Support", ""),
            "project": root.findtext("Project", ""),
            "category": root.findtext("Category", ""),
            "description": root.findtext("Description", ""),
            "overview": root.findtext("Overview", ""),
        }
        
        # Extract ports from Config elements
        ports = []
        for config in root.findall(".//Config"):
            if config.get("Type") == "Port":
                target = config.get("Target", "")
                default = config.get("Default", "")
                if target:
                    ports.append({"target": target, "default": default})
        template["ports"] = ports
        
        return template
    except ET.ParseError as e:
        return {"path": str(xml_path), "error": f"XML parse error: {e}"}


def find_missing_fields(template: dict[str, Any]) -> list[str]:
    """Identify which fields are missing from a template."""
    missing = []
    
    if not template.get("webui"):
        missing.append("WebUI")
    if not template.get("icon"):
        missing.append("Icon")
    if not template.get("support"):
        missing.append("Support")
    if not template.get("project"):
        missing.append("Project")
    if not template.get("category"):
        missing.append("Category")
        
    return missing


def infer_webui_from_ports(template: dict[str, Any]) -> str | None:
    """Infer WebUI URL from exposed ports."""
    ports = template.get("ports", [])
    if not ports:
        return None
    
    # Use first port as the main web UI
    main_port = ports[0].get("default") or ports[0].get("target")
    if main_port:
        return f"http://[IP]:[PORT:{main_port}]"
    
    return None


def infer_icon_from_repo(repository: str) -> str | None:
    """Try to infer icon URL from repository name."""
    # Common patterns for icon sources
    repo_lower = repository.lower()
    
    # LinuxServer.io icons
    if "linuxserver" in repo_lower or "lscr.io/linuxserver" in repo_lower:
        # Extract app name after linuxserver/
        match = re.search(r'linuxserver/([^:/]+)', repo_lower)
        if match:
            app_name = match.group(1)
            return f"https://raw.githubusercontent.com/linuxserver/docker-templates/master/linuxserver.io/img/{app_name}-logo.png"
    
    # Binhex icons
    if "binhex" in repo_lower:
        match = re.search(r'binhex/arch-([^:/]+)', repo_lower)
        if match:
            app_name = match.group(1)
            return f"https://raw.githubusercontent.com/binhex/docker-templates/master/binhex/images/{app_name}-icon.png"
    
    # Hotio icons
    if "hotio" in repo_lower:
        match = re.search(r'hotio/([^:/]+)', repo_lower)
        if match:
            app_name = match.group(1)
            return f"https://hotio.dev/webhook-avatars/{app_name}.png"
    
    return None


def infer_support_from_repo(repository: str) -> str | None:
    """Try to infer support URL from repository."""
    repo_lower = repository.lower()
    
    # GitHub repos
    if "github.com" in repo_lower or "ghcr.io" in repo_lower:
        # Extract owner/repo
        match = re.search(r'(?:github\.com|ghcr\.io)[/:]([^/]+/[^:/]+)', repo_lower)
        if match:
            owner_repo = match.group(1)
            return f"https://github.com/{owner_repo}/issues"
    
    # Docker Hub
    if "docker.io" in repo_lower or "/" in repo_lower:
        # Assume it's a GitHub project with same name
        parts = repo_lower.split("/")
        if len(parts) >= 2:
            repo_name = parts[-1].split(":")[0]
            return f"https://github.com/search?q={repo_name}"
    
    return None


def update_template_xml(xml_path: Path, updates: dict[str, str]) -> bool:
    """Update specific fields in a template XML file."""
    try:
        tree = ET.parse(xml_path)
        root = tree.getroot()
        
        for field, value in updates.items():
            elem = root.find(field)
            if elem is None:
                elem = ET.SubElement(root, field)
            elem.text = value
        
        tree.write(xml_path, encoding="utf-8", xml_declaration=True)
        return True
    except Exception as e:
        print(f"Error updating {xml_path}: {e}")
        return False


@app.list_tools()
async def list_tools() -> list[Tool]:
    """List available MCP tools."""
    return [
        Tool(
            name="scan_templates",
            description="Scan all user templates and report missing fields (WebUI, Icon, Support, Project)",
            inputSchema={
                "type": "object",
                "properties": {
                    "filter": {
                        "type": "string",
                        "description": "Optional filter by container name (substring match)"
                    }
                },
                "required": []
            }
        ),
        Tool(
            name="get_template",
            description="Get full template details by name",
            inputSchema={
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": "Template/container name"
                    }
                },
                "required": ["name"]
            }
        ),
        Tool(
            name="auto_fix_template",
            description="Automatically infer and fix missing metadata for a template",
            inputSchema={
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": "Template/container name"
                    },
                    "dry_run": {
                        "type": "boolean",
                        "description": "If true, show what would be changed without applying"
                    }
                },
                "required": ["name"]
            }
        ),
        Tool(
            name="update_template_field",
            description="Update a specific field in a template",
            inputSchema={
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": "Template/container name"
                    },
                    "field": {
                        "type": "string",
                        "enum": ["WebUI", "Icon", "Support", "Project", "Category"],
                        "description": "Field to update"
                    },
                    "value": {
                        "type": "string",
                        "description": "New value for the field"
                    }
                },
                "required": ["name", "field", "value"]
            }
        ),
        Tool(
            name="fix_all_missing_webui",
            description="Add WebUI links to all templates that have exposed ports but no WebUI",
            inputSchema={
                "type": "object",
                "properties": {
                    "dry_run": {
                        "type": "boolean",
                        "description": "If true, show what would be changed without applying"
                    }
                },
                "required": []
            }
        ),
        Tool(
            name="audit_templates",
            description="Comprehensive audit report of all templates",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="search_ca_catalog",
            description="Search the Community Applications catalog for apps",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Search query (matches name, repository, overview)"
                    },
                    "limit": {
                        "type": "integer",
                        "description": "Maximum results to return (default 20)"
                    }
                },
                "required": ["query"]
            }
        ),
        Tool(
            name="get_ca_template",
            description="Get full template details from CA catalog by name",
            inputSchema={
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": "Template name"
                    }
                },
                "required": ["name"]
            }
        ),
        Tool(
            name="install_container",
            description="Install a new Docker container from CA catalog or custom template XML",
            inputSchema={
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": "Container name"
                    },
                    "repository": {
                        "type": "string",
                        "description": "Docker image repository (e.g., 'linuxserver/plex:latest')"
                    },
                    "from_ca": {
                        "type": "boolean",
                        "description": "If true, install from CA catalog by name instead of custom template"
                    },
                    "autostart": {
                        "type": "boolean",
                        "description": "Start container immediately and add to autostart (default: false)"
                    },
                    "ports": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Port mappings in format 'host:container/tcp' or 'host:container/udp'"
                    },
                    "volumes": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Volume mappings in format 'host:container:mode'"
                    },
                    "env": {
                        "type": "object",
                        "description": "Environment variables as key-value pairs"
                    },
                    "network": {
                        "type": "string",
                        "description": "Network mode (default: bridge)"
                    },
                    "extra_params": {
                        "type": "string",
                        "description": "Additional docker run parameters"
                    }
                },
                "required": ["name"]
            }
        ),
        Tool(
            name="install_from_xml",
            description="Install a container from a custom template XML string",
            inputSchema={
                "type": "object",
                "properties": {
                    "xml": {
                        "type": "string",
                        "description": "Template XML content"
                    },
                    "autostart": {
                        "type": "boolean",
                        "description": "Start container immediately (default: false)"
                    }
                },
                "required": ["xml"]
            }
        )
    ]


@app.call_tool()
async def call_tool(name: str, arguments: dict[str, Any]) -> list[TextContent]:
    """Handle MCP tool calls."""
    
    if name == "scan_templates":
        filter_name = arguments.get("filter", "")
        results = []
        
        for xml_file in TEMPLATES_DIR.glob("*.xml"):
            template = parse_template(xml_file)
            
            if "error" in template:
                continue
            
            if filter_name and filter_name.lower() not in template["name"].lower():
                continue
            
            missing = find_missing_fields(template)
            if missing:
                results.append({
                    "name": template["name"],
                    "path": template["path"],
                    "missing": missing,
                    "repository": template.get("repository", "")
                })
        
        return [TextContent(
            type="text",
            text=json.dumps({
                "total_scanned": len(list(TEMPLATES_DIR.glob("*.xml"))),
                "templates_with_issues": len(results),
                "results": results
            }, indent=2)
        )]
    
    elif name == "get_template":
        template_name = arguments["name"]
        
        # Find matching template
        for xml_file in TEMPLATES_DIR.glob("*.xml"):
            template = parse_template(xml_file)
            if template.get("name", "").lower() == template_name.lower():
                return [TextContent(
                    type="text",
                    text=json.dumps(template, indent=2)
                )]
        
        return [TextContent(
            type="text",
            text=f"Template '{template_name}' not found"
        )]
    
    elif name == "auto_fix_template":
        template_name = arguments["name"]
        dry_run = arguments.get("dry_run", False)
        
        # Find template
        for xml_file in TEMPLATES_DIR.glob("*.xml"):
            template = parse_template(xml_file)
            if template.get("name", "").lower() == template_name.lower():
                updates = {}
                
                # Try to infer WebUI
                if not template.get("webui"):
                    webui = infer_webui_from_ports(template)
                    if webui:
                        updates["WebUI"] = webui
                
                # Try to infer Icon
                if not template.get("icon"):
                    icon = infer_icon_from_repo(template.get("repository", ""))
                    if icon:
                        updates["Icon"] = icon
                
                # Try to infer Support
                if not template.get("support"):
                    support = infer_support_from_repo(template.get("repository", ""))
                    if support:
                        updates["Support"] = support
                
                if not updates:
                    return [TextContent(
                        type="text",
                        text=f"No auto-fixes available for '{template_name}'"
                    )]
                
                if dry_run:
                    return [TextContent(
                        type="text",
                        text=json.dumps({
                            "template": template_name,
                            "proposed_updates": updates,
                            "dry_run": True
                        }, indent=2)
                    )]
                
                # Apply updates
                if update_template_xml(Path(template["path"]), updates):
                    return [TextContent(
                        type="text",
                        text=json.dumps({
                            "template": template_name,
                            "applied_updates": updates,
                            "status": "success"
                        }, indent=2)
                    )]
                else:
                    return [TextContent(
                        type="text",
                        text=f"Failed to update template '{template_name}'"
                    )]
        
        return [TextContent(
            type="text",
            text=f"Template '{template_name}' not found"
        )]
    
    elif name == "update_template_field":
        template_name = arguments["name"]
        field = arguments["field"]
        value = arguments["value"]
        
        # Find template
        for xml_file in TEMPLATES_DIR.glob("*.xml"):
            template = parse_template(xml_file)
            if template.get("name", "").lower() == template_name.lower():
                if update_template_xml(Path(template["path"]), {field: value}):
                    return [TextContent(
                        type="text",
                        text=f"Updated {field} for '{template_name}' to: {value}"
                    )]
                else:
                    return [TextContent(
                        type="text",
                        text=f"Failed to update {field} for '{template_name}'"
                    )]
        
        return [TextContent(
            type="text",
            text=f"Template '{template_name}' not found"
        )]
    
    elif name == "fix_all_missing_webui":
        dry_run = arguments.get("dry_run", False)
        fixes = []
        
        for xml_file in TEMPLATES_DIR.glob("*.xml"):
            template = parse_template(xml_file)
            
            if "error" in template:
                continue
            
            if not template.get("webui") and template.get("ports"):
                webui = infer_webui_from_ports(template)
                if webui:
                    fixes.append({
                        "name": template["name"],
                        "path": template["path"],
                        "proposed_webui": webui
                    })
                    
                    if not dry_run:
                        update_template_xml(Path(template["path"]), {"WebUI": webui})
        
        return [TextContent(
            type="text",
            text=json.dumps({
                "dry_run": dry_run,
                "templates_fixed": len(fixes),
                "fixes": fixes
            }, indent=2)
        )]
    
    elif name == "audit_templates":
        total = 0
        missing_webui = 0
        missing_icon = 0
        missing_support = 0
        missing_project = 0
        
        for xml_file in TEMPLATES_DIR.glob("*.xml"):
            template = parse_template(xml_file)
            
            if "error" in template:
                continue
            
            total += 1
            
            if not template.get("webui"):
                missing_webui += 1
            if not template.get("icon"):
                missing_icon += 1
            if not template.get("support"):
                missing_support += 1
            if not template.get("project"):
                missing_project += 1
        
        return [TextContent(
            type="text",
            text=json.dumps({
                "total_templates": total,
                "missing_webui": missing_webui,
                "missing_icon": missing_icon,
                "missing_support": missing_support,
                "missing_project": missing_project
            }, indent=2)
        )]
    
    elif name == "search_ca_catalog":
        query = arguments["query"].lower()
        limit = arguments.get("limit", 20)
        
        catalog = load_ca_catalog()
        results = []
        
        for name, template in catalog.items():
            # Search in name, repository, overview
            searchable = f"{name} {template.get('repository', '')} {template.get('overview', '')}".lower()
            if query in searchable:
                results.append({
                    "name": name,
                    "repository": template.get("repository", ""),
                    "overview": template.get("overview", "")[:200],
                    "category": template.get("category", "")
                })
                
                if len(results) >= limit:
                    break
        
        return [TextContent(
            type="text",
            text=json.dumps({
                "query": query,
                "results_found": len(results),
                "results": results
            }, indent=2)
        )]
    
    elif name == "get_ca_template":
        template_name = arguments["name"]
        
        catalog = load_ca_catalog()
        template = catalog.get(template_name)
        
        if not template:
            return [TextContent(
                type="text",
                text=f"Template '{template_name}' not found in CA catalog"
            )]
        
        return [TextContent(
            type="text",
            text=json.dumps(template, indent=2)
        )]
    
    elif name == "install_container":
        container_name = arguments["name"]
        from_ca = arguments.get("from_ca", False)
        autostart = arguments.get("autostart", False)
        
        # Build template data
        template = {
            "name": container_name,
            "repository": arguments.get("repository", ""),
            "network": arguments.get("network", "bridge"),
            "extra_params": arguments.get("extra_params", ""),
            "config": []
        }
        
        # If from CA catalog, load template data
        if from_ca:
            catalog = load_ca_catalog()
            ca_template = catalog.get(container_name)
            if not ca_template:
                return [TextContent(
                    type="text",
                    text=f"Template '{container_name}' not found in CA catalog. Use from_ca=false and provide repository."
                )]
            
            # Merge CA template data
            template["repository"] = ca_template.get("repository", "")
            template["network"] = ca_template.get("network", "bridge")
            template["extra_params"] = ca_template.get("ExtraParams", "")
            template["config"] = ca_template.get("Config", [])
        else:
            # Use provided ports, volumes, env
            if not template["repository"]:
                return [TextContent(
                    type="text",
                    text="Repository is required when from_ca=false"
                )]
            
            # Add ports
            for port in arguments.get("ports", []):
                parts = port.split(":")
                if len(parts) >= 2:
                    template["config"].append({
                        "type": "port",
                        "target": parts[1],
                        "value": parts[0],
                        "mode": parts[1].split("/")[-1] if "/" in parts[1] else "tcp"
                    })
            
            # Add volumes
            for vol in arguments.get("volumes", []):
                parts = vol.split(":")
                if len(parts) >= 2:
                    template["config"].append({
                        "type": "path",
                        "target": parts[1],
                        "value": parts[0],
                        "mode": parts[2] if len(parts) > 2 else "rw"
                    })
            
            # Add environment variables
            for key, value in arguments.get("env", {}).items():
                template["config"].append({
                    "type": "variable",
                    "target": key,
                    "value": str(value)
                })
        
        # Build and execute docker command
        cmd = build_docker_command(template, autostart=autostart)
        success, output = execute_docker_command(cmd)
        
        if not success:
            return [TextContent(
                type="text",
                text=f"Failed to install container: {output}"
            )]
        
        # Save template XML
        xml_content = create_template_xml(template)
        template_path = save_template_xml(template, xml_content)
        
        # Add to autostart if requested
        if autostart:
            add_to_autostart(container_name)
        
        return [TextContent(
            type="text",
            text=json.dumps({
                "status": "success",
                "container": container_name,
                "template_saved": str(template_path),
                "autostart": autostart,
                "docker_output": output
            }, indent=2)
        )]
    
    elif name == "install_from_xml":
        xml_content = arguments["xml"]
        autostart = arguments.get("autostart", False)
        
        try:
            # Parse XML to extract template data
            root = ET.fromstring(xml_content)
            
            template = {
                "name": root.findtext("Name", ""),
                "repository": root.findtext("Repository", ""),
                "network": root.findtext("Network", "bridge"),
                "extra_params": root.findtext("ExtraParams", ""),
                "config": []
            }
            
            if not template["name"] or not template["repository"]:
                return [TextContent(
                    type="text",
                    text="XML must contain Name and Repository elements"
                )]
            
            # Extract Config elements
            for config_elem in root.findall(".//Config"):
                config = {
                    "name": config_elem.get("Name", ""),
                    "type": config_elem.get("Type", ""),
                    "target": config_elem.get("Target", ""),
                    "default": config_elem.get("Default", ""),
                    "mode": config_elem.get("Mode", "")
                }
                template["config"].append(config)
            
            # Build and execute docker command
            cmd = build_docker_command(template, autostart=autostart)
            success, output = execute_docker_command(cmd)
            
            if not success:
                return [TextContent(
                    type="text",
                    text=f"Failed to install container: {output}"
                )]
            
            # Save template XML
            template_path = save_template_xml(template, xml_content)
            
            # Add to autostart if requested
            if autostart:
                add_to_autostart(template["name"])
            
            return [TextContent(
                type="text",
                text=json.dumps({
                    "status": "success",
                    "container": template["name"],
                    "template_saved": str(template_path),
                    "autostart": autostart,
                    "docker_output": output
                }, indent=2)
            )]
            
        except ET.ParseError as e:
            return [TextContent(
                type="text",
                text=f"Invalid XML: {e}"
            )]
    
    else:
        return [TextContent(
            type="text",
            text=f"Unknown tool: {name}"
        )]


async def main():
    """Run the MCP server."""
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream)


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())