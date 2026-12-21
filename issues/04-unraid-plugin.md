# Create Unraid plugin (.plg) for easy installation

**Label:** enhancement

## Description

Package the MCP server as an Unraid plugin that can be installed via the Unraid web UI (Plugins tab). Include proper .plg file with metadata, dependencies, and installation scripts.

## Use Case

Currently, users must manually:
1. SSH into their Unraid server
2. Install Python dependencies
3. Copy files to the correct location
4. Configure the MCP server

This is complex and error-prone for non-technical users.

## Proposed Solution

Create a proper Unraid plugin (.plg file) that:
- Installs automatically via Plugins tab
- Handles all dependencies (Python, MCP SDK)
- Sets up the MCP server correctly
- Provides configuration options
- Includes uninstall script

## Plugin Structure

```
unraid-docker-template-mcp.plg
├── Metadata (name, version, description)
├── Installation script
│   ├── Install Python dependencies
│   ├── Copy files to /usr/local/emhttp/plugins/
│   ├── Set up MCP server
│   └── Configure autostart
├── Uninstallation script
│   ├── Remove files
│   ├── Remove dependencies
│   └── Clean up configuration
└── Configuration page (optional)
```

## Acceptance Criteria

- [ ] .plg file created with proper metadata
- [ ] Installation script handles all dependencies
- [ ] Uninstallation script cleans up properly
- [ ] Plugin appears in Plugins tab
- [ ] Plugin can be installed/uninstalled via web UI
- [ ] MCP server starts automatically after installation
- [ ] Configuration options available (optional)
- [ ] Tests added for plugin installation
- [ ] Documentation updated

## Additional Context

This issue was identified during the initial development of the Unraid Docker Template MCP server installation capabilities.