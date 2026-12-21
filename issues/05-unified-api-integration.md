# Integrate with unraid-management-agent for unified API

**Label:** enhancement

## Description

Combine the template management and installation capabilities with the existing unraid-management-agent to provide a single unified MCP endpoint for all Docker operations. Eliminate the need for two separate MCP servers.

## Use Case

Currently, users must connect to two separate MCP servers:
1. `unraid-management-agent` (port 8043) - Container runtime operations
2. `unraid-docker-template-mcp` (stdio) - Template management and installation

This is confusing and requires managing two separate connections.

## Proposed Solution

- Merge template management tools into unraid-management-agent
- Or create a unified MCP server that proxies both
- Provide single endpoint for all Docker operations
- Maintain backward compatibility

## Options

### Option 1: Merge into unraid-management-agent
- Add template tools to the Go binary
- Requires modifying upstream project
- Single binary, single process

### Option 2: Create unified proxy server
- New MCP server that proxies to both backends
- Easier to implement
- Still two processes, but one endpoint

### Option 3: Extend unraid-management-agent via plugin
- Add template tools as a plugin to the agent
- Keeps code separate but unified endpoint
- Best of both worlds

## Acceptance Criteria

- [ ] Decision made on integration approach
- [ ] Implementation completed
- [ ] Single MCP endpoint for all operations
- [ ] Backward compatibility maintained
- [ ] Documentation updated
- [ ] Tests added for integration

## Additional Context

This issue was identified during the initial development of the Unraid Docker Template MCP server installation capabilities.