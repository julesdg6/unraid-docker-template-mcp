# Installation Tools Added

The Unraid Docker Template MCP server now includes container installation capabilities:

## New Tools

### 1. search_ca_catalog
Search the Community Applications catalog for apps.

**Parameters:**
- `query` (required): Search query (matches name, repository, overview)
- `limit` (optional): Maximum results to return (default 20)

**Example:**
```json
{
  "query": "plex",
  "limit": 5
}
```

### 2. get_ca_template
Get full template details from CA catalog by name.

**Parameters:**
- `name` (required): Template name

**Example:**
```json
{
  "name": "KeepSift"
}
```

### 3. install_container
Install a new Docker container from CA catalog or custom template.

**Parameters:**
- `name` (required): Container name
- `repository` (optional): Docker image repository (e.g., 'linuxserver/plex:latest')
- `from_ca` (optional): If true, install from CA catalog by name (default: false)
- `autostart` (optional): Start container immediately and add to autostart (default: false)
- `ports` (optional): Port mappings in format 'host:container/tcp' or 'host:container/udp'
- `volumes` (optional): Volume mappings in format 'host:container:mode'
- `env` (optional): Environment variables as key-value pairs
- `network` (optional): Network mode (default: bridge)
- `extra_params` (optional): Additional docker run parameters

**Examples:**

Install from CA catalog:
```json
{
  "name": "KeepSift",
  "from_ca": true,
  "autostart": false
}
```

Install custom container:
```json
{
  "name": "my-plex",
  "repository": "linuxserver/plex:latest",
  "ports": ["9000:9000"],
  "volumes": ["/mnt/user/appdata/plex:/config"],
  "env": {"PUID": "99", "PGID": "100"},
  "autostart": true
}
```

### 4. install_from_xml
Install a container from a custom template XML string.

**Parameters:**
- `xml` (required): Template XML content
- `autostart` (optional): Start container immediately (default: false)

**Example:**
```json
{
  "xml": "<?xml version=\"1.0\"?>\n<Container version=\"2\">\n  <Name>my-app</Name>\n  <Repository>myapp:latest</Repository>\n  ...\n</Container>",
  "autostart": false
}
```

## Notes

- The CA catalog is loaded from `/tmp/community.applications/tempFiles/templates_new.json`
- Templates are saved to `/boot/config/plugins/dockerMan/templates-user/my-{name}.xml`
- Autostart entries are added to `/var/lib/docker/unraid-autostart`
- Docker commands are executed with a 5-minute timeout for image pulls
- The installation tools work independently of the unraid-management-agent's CA tools

## Limitations

- CA catalog may be limited if not populated by the Unraid web UI
- Custom installations require explicit repository, ports, and volumes
- No dependency resolution (install prerequisites manually)
- No automatic icon/WebUI inference during installation (use auto_fix_template after)
