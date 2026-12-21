# Add dry-run mode for testing installations

**Label:** enhancement

## Description

Add a `dry_run` parameter to the `install_container` and `install_from_xml` tools to allow testing installations without actually executing them.

## Use Case

Currently, installations execute immediately via docker commands. This makes it difficult to test installation configurations before committing to actual container creation.

## Proposed Solution

Add a `dry_run: boolean` parameter (default: false) that:
- Validates the installation configuration
- Shows what docker command would be executed
- Saves the template XML without executing docker create
- Returns the generated command for review

## Example Usage

```python
result = await call_tool('install_container', {
    'name': 'my-app',
    'repository': 'linuxserver/plex:latest',
    'ports': ['9000:9000'],
    'dry_run': True  # Show command without executing
})
```

## Benefits

- Safer testing of installation configurations
- Better debugging of docker command generation
- Ability to preview installations before committing
- Reduced risk of failed installations due to configuration errors

## Acceptance Criteria

- [ ] `dry_run` parameter added to install_container tool
- [ ] `dry_run` parameter added to install_from_xml tool
- [ ] Validation logic implemented
- [ ] Docker command generation shown in response when dry_run=true
- [ ] No actual docker execution when dry_run=true
- [ ] Tests added for dry_run functionality
- [ ] Documentation updated

## Additional Context

This issue was identified during the initial development of the Unraid Docker Template MCP server installation capabilities.