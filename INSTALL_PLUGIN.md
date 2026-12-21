# Installing the Unraid Docker Template MCP Plugin

## Quick Install (via Web UI)

1. **Download the plugin file:**
   - Download `unraid-docker-template-mcp.plg` from the repository
   - Or copy it to your Unraid server: `/boot/config/plugins/unraid-docker-template-mcp.plg`

2. **Install via Web UI:**
   - Go to Unraid web UI → Plugins tab
   - Click "Install Plugin"
   - Select `unraid-docker-template-mcp.plg`
   - Click "Install"

3. **Verify installation:**
   - The plugin should appear in the Plugins list
   - Check that it's enabled

## Manual Install (via SSH)

If you prefer to install manually:

```bash
# Copy plugin file to Unraid server
scp unraid-docker-template-mcp.plg root@192.168.1.64:/boot/config/plugins/

# SSH into Unraid server
ssh root@192.168.1.64

# Run the install script from the .plg file
# (The install script is embedded in the .plg file)
```

## What Gets Installed

The plugin installs:
- **Main server:** `/usr/local/emhttp/plugins/unraid-docker-template-mcp/src/server.py`
- **Requirements:** `/usr/local/emhttp/plugins/unraid-docker-template-mcp/requirements.txt`
- **Documentation:** `/usr/local/emhttp/plugins/unraid-docker-template-mcp/README.md`
- **Symlink:** `/usr/local/bin/unraid-docker-template-mcp`

## Using the MCP Server

The MCP server uses stdio transport, so it's designed to be used by MCP clients:

```python
from src.server import list_tools, call_tool
import asyncio

# List available tools
tools = await list_tools()
print(f"Available tools: {len(tools)}")

# Call a tool
result = await call_tool('audit_templates', {})
print(result)
```

## Uninstalling

To uninstall:
1. Go to Unraid web UI → Plugins tab
2. Find "Unraid Docker Template MCP"
3. Click "Remove"

Or manually:
```bash
ssh root@192.168.1.64
rm -rf /usr/local/emhttp/plugins/unraid-docker-template-mcp
rm -f /usr/local/bin/unraid-docker-template-mcp
```

## Troubleshooting

### Plugin doesn't appear in web UI
- Make sure the .plg file is in `/boot/config/plugins/`
- Check that the file is valid XML
- Try refreshing the web UI

### Installation fails
- Check that Python 3.12+ is installed: `python3 --version`
- Check that pip is available: `pip3 --version`
- Install dependencies manually: `pip3 install mcp<2.0`

### MCP server doesn't work
- Check that the server file exists: `ls /usr/local/emhttp/plugins/unraid-docker-template-mcp/src/server.py`
- Test the server: `python3 /usr/local/emhttp/plugins/unraid-docker-template-mcp/src/server.py`
- Check logs for errors

## Configuration

The plugin includes basic configuration options:
- **ENABLE_MCP:** Enable/disable the MCP server (default: true)
- **LOG_LEVEL:** Logging level (debug, info, warning, error) (default: info)

Configuration is stored in `/boot/config/plugins/unraid-docker-template-mcp.cfg`

## Next Steps

After installation:
1. Test the MCP server with a simple tool call
2. Set up an MCP client to connect to the server
3. Explore the available tools (see README.md)
4. Create GitHub issues for future enhancements (see CREATE_ISSUES.md)

## Support

For issues or questions:
- Check the documentation in `/usr/local/emhttp/plugins/unraid-docker-template-mcp/`
- Review the issue templates in `issues/` directory
- Create an issue on GitHub (once repository is set up)
