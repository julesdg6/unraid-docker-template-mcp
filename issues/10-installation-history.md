# Add installation history and audit log

**Label:** enhancement

## Description

Track all container installations with timestamps, parameters used, and success/failure status. Provide tools to query installation history and troubleshoot issues.

## Use Case

Currently, there's no record of:
- What containers were installed
- When they were installed
- What parameters were used
- Whether installations succeeded or failed
- What errors occurred

This makes troubleshooting difficult and provides no audit trail.

## Proposed Solution

Implement installation history tracking:
- Log all installation attempts
- Record parameters, timestamp, result
- Store in persistent storage (JSON file or SQLite)
- Provide tools to query history
- Include error messages for failed installations

## Data to Track

### Installation Record
- Timestamp (start/end)
- Container name
- Repository
- Parameters (ports, volumes, env vars)
- Source (CA catalog or custom)
- Status (success/failed)
- Error message (if failed)
- Docker command executed
- Template XML path

### Query Capabilities
- List all installations
- Filter by container name
- Filter by date range
- Filter by status
- Get details for specific installation

## Storage Options

### Option 1: JSON File
- Simple, human-readable
- Easy to backup
- May grow large over time

### Option 2: SQLite Database
- More robust for large datasets
- Better querying capabilities
- More complex setup

## Acceptance Criteria

- [ ] Installation tracking implemented
- [ ] Persistent storage set up
- [ ] Query tools implemented
- [ ] Error logging working
- [ ] History can be exported
- [ ] Tests added for history tracking
- [ ] Documentation updated

## Additional Context

This issue was identified during the initial development of the Unraid Docker Template MCP server installation capabilities.