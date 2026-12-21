# Add support for docker-compose based installations

**Label:** enhancement

## Description

Allow installing containers defined in docker-compose.yml files. Parse compose files and convert to Unraid template format or execute directly.

## Use Case

Many modern applications are distributed as docker-compose stacks rather than individual containers. Users currently must:
1. Manually parse the compose file
2. Identify each service
3. Create separate templates for each
4. Install them in correct order
5. Configure networking between them

This is tedious and error-prone.

## Proposed Solution

Add support for docker-compose installations:
- Parse docker-compose.yml files
- Convert services to Unraid templates
- Handle inter-service dependencies
- Set up networking automatically
- Install all services in correct order

## Features

### Compose File Parsing
- Parse YAML syntax
- Extract service definitions
- Identify dependencies (depends_on)
- Extract ports, volumes, environment variables

### Template Conversion
- Convert each service to Unraid template
- Preserve all configuration
- Set up networking between services
- Handle shared volumes

### Installation
- Install services in dependency order
- Set up networks automatically
- Configure inter-service communication
- Report installation progress

## Example

```yaml
version: '3'
services:
  db:
    image: postgres:13
    environment:
      POSTGRES_PASSWORD: ***
  app:
    image: myapp:latest
    depends_on:
      - db
    ports:
      - "8080:8080"
```

Should create two templates (db, app) and install them in order.

## Acceptance Criteria

- [ ] Compose file parsing implemented
- [ ] Service extraction working
- [ ] Dependency resolution implemented
- [ ] Template conversion working
- [ ] Networking setup automated
- [ ] Installation in correct order
- [ ] Tests added for compose installations
- [ ] Documentation updated

## Additional Context

This issue was identified during the initial development of the Unraid Docker Template MCP server installation capabilities.