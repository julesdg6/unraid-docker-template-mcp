# Add dependency resolution for container installations

**Label:** enhancement

## Description

Parse template dependencies from CA catalog and automatically install prerequisites before installing the main container. Currently users must manually identify and install dependencies.

## Use Case

Many containers require other containers or services to be installed first (e.g., databases, reverse proxies, VPN clients). Users currently have to:
1. Manually research dependencies
2. Install each dependency separately
3. Configure them correctly
4. Then install the main container

This is error-prone and time-consuming.

## Proposed Solution

- Parse `<Requires>` or dependency fields from CA template XML
- Identify prerequisite containers
- Check if prerequisites are already installed
- Install missing prerequisites in correct order
- Report installation progress and status

## Example Scenario

Installing a container that requires:
- A database (e.g., MariaDB, PostgreSQL)
- A reverse proxy (e.g., Nginx Proxy Manager)
- A VPN client (e.g., Gluetun)

The tool should automatically detect these dependencies and install them in the correct order.

## Acceptance Criteria

- [ ] Dependency parsing implemented for CA templates
- [ ] Dependency graph built to determine installation order
- [ ] Check for already-installed dependencies
- [ ] Install missing dependencies automatically
- [ ] Handle circular dependencies gracefully
- [ ] Report installation progress
- [ ] Tests added for dependency resolution
- [ ] Documentation updated

## Additional Context

This issue was identified during the initial development of the Unraid Docker Template MCP server installation capabilities.