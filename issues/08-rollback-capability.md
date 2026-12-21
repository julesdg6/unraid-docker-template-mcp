# Add rollback capability for failed installations

**Label:** enhancement

## Description

If an installation fails partway through (e.g., container created but not started), automatically clean up partial state. Remove created containers, volumes, and template files on failure.

## Use Case

Currently, if an installation fails:
- Container may be left in created/stopped state
- Template XML file may remain
- Autostart entry may be added
- User must manually clean up

This leaves the system in an inconsistent state and requires manual intervention.

## Proposed Solution

Implement transactional installation with automatic rollback:
- Track all resources created during installation
- On failure, automatically remove created resources
- Provide clear error messages about what was rolled back
- Log rollback actions for debugging

## Resources to Track

- Container (created/started)
- Template XML file
- Autostart entry
- Volumes (if auto-created)
- Networks (if auto-created)

## Rollback Strategy

1. **Container Creation Failed**
   - No rollback needed (nothing created)

2. **Container Started Failed**
   - Remove created container
   - Remove template XML
   - Remove autostart entry

3. **Template Save Failed**
   - Remove created container
   - Remove autostart entry

4. **Autostart Addition Failed**
   - Remove created container
   - Remove template XML

## Acceptance Criteria

- [ ] Resource tracking implemented
- [ ] Rollback logic implemented for each failure scenario
- [ ] Clear error messages about rollback
- [ ] Rollback actions logged
- [ ] Tests added for rollback scenarios
- [ ] Documentation updated

## Additional Context

This issue was identified during the initial development of the Unraid Docker Template MCP server installation capabilities.