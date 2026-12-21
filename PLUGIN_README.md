# Docker Template MCP - Unraid Plugin

This plugin adds an MCP server to Unraid for managing Docker container templates.

## Installation

1. Copy `unraid-docker-template-mcp.plg` to `/boot/config/plugins/`
2. Install via Unraid web UI: Plugins → Install Plugin

## Configuration

The MCP server runs on port 8044 by default. Configure in `/boot/config/plugins/docker-template-mcp.cfg`:

```
PORT="8044"
ENABLED="true"
```

## Usage

Connect via MCP at `http://[UNRAID_IP]:8044/mcp`

Available tools:
- `scan_templates` — Find templates with missing fields
- `get_template` — Get full template details
- `auto_fix_template` — Automatically fix missing metadata
- `update_template_field` — Update specific field
- `fix_all_missing_webui` — Batch fix WebUI links
- `audit_templates` — Comprehensive audit report

## Development

Source code: https://github.com/julesdg6/unraid-docker-template-mcp