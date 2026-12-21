# Add automatic icon/WebUI inference during installation

**Label:** enhancement

## Description

When installing containers, automatically infer WebUI ports and icons from common patterns (e.g., port 80/443 = web UI, common icon URLs for popular apps). Reduce manual configuration needed.

## Use Case

Currently, users must manually specify WebUI ports and icon URLs when installing containers. This is tedious and error-prone, especially for less common containers.

## Proposed Solution

- Detect common WebUI port patterns (80, 443, 8080, 9000, etc.)
- Infer WebUI URL from exposed ports
- Use icon inference service or pattern matching for popular apps
- Fall back to default Unraid icon if no match found
- Allow users to override inferred values

## Example Patterns

- Port 80/443 → WebUI available
- Port 8080 → Common web UI port
- Port 9000 → Plex, Jellyseerr, etc.
- Repository name patterns → Icon inference (e.g., "linuxserver/plex" → Plex icon)

## Acceptance Criteria

- [ ] WebUI port detection implemented
- [ ] WebUI URL inference from ports
- [ ] Icon inference service or pattern matching implemented
- [ ] Fallback to default icon when no match
- [ ] Users can override inferred values
- [ ] Tests added for inference logic
- [ ] Documentation updated

## Additional Context

This issue was identified during the initial development of the Unraid Docker Template MCP server installation capabilities.