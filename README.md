# Unraid Docker Template MCP

An MCP server for managing Unraid Docker container templates. Fix missing WebUI links, icons, support URLs, and other metadata that makes containers appear properly in the Unraid UI.

## Features

- **Scan templates** — Find containers missing WebUI, Icon, Support, or Project fields
- **Auto-fix metadata** — Infer and populate missing fields from Docker Hub, GitHub, and known patterns
- **Update template XML** — Patch existing templates with proper Unraid UI components
- **Validate templates** — Check for malformed XML or invalid field values
- **MCP server** — Expose all operations via Model Context Protocol

## Installation

1. Copy `unraid-docker-template-mcp.plg` to `/boot/config/plugins/`
2. Install via Unraid web UI: Plugins → Install Plugin
3. Or manually: `installpkg /boot/config/plugins/unraid-docker-template-mcp.plg`

The MCP server will be available at `http://[UNRAID_IP]:8044/mcp`

## MCP Tools

### Template Management

- `scan_templates` — Scan all user templates and report missing fields
- `get_template` — Get full template XML by name
- `update_template_field` — Update a specific field in a template
- `auto_fix_template` — Automatically infer and fix missing metadata
- `validate_template` — Check template for errors

### Batch Operations

- `fix_all_missing_webui` — Add WebUI links to all templates that have exposed ports
- `fix_all_missing_icons` — Find and set icons from known sources
- `audit_templates` — Comprehensive audit report

## Usage with Hermes

Add to your MCP configuration:

```json
{
  "mcpServers": {
    "unraid-docker-templates": {
      "url": "http://192.168.1.64:8044/mcp"
    }
  }
}
```

## Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run locally for testing
python src/server.py

# Build plugin package
./scripts/build-plugin.sh
```

## License

MIT