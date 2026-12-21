# GitHub Issues for Future Enhancements

This directory contains issue templates for future enhancements to the Unraid Docker Template MCP server.

## How to Create These Issues

### Option 1: Manual Creation via GitHub Web UI

1. Go to https://github.com/new and create repository `julesdg6/unraid-docker-template-mcp`
2. Push the code: `git push -u origin main`
3. Go to the Issues tab and create each issue manually using the content from the files in this directory

### Option 2: Using GitHub CLI (after authentication)

1. Authenticate: `gh auth login`
2. Create repository: `gh repo create julesdg6/unraid-docker-template-mcp --public`
3. Push code: `git push -u origin main`
4. Create issues using the CLI commands below

## Issue List

### 1. Add dry-run mode for testing installations
**Label:** enhancement  
Add a `dry_run` parameter to install_container and install_from_xml tools to allow testing installations without actually executing them. This would validate the configuration, show the docker command that would be executed, and save the template XML without running docker create.

### 2. Add dependency resolution for container installations
**Label:** enhancement  
Parse template dependencies from CA catalog and automatically install prerequisites before installing the main container. Currently users must manually identify and install dependencies.

### 3. Add automatic icon/WebUI inference during installation
**Label:** enhancement  
When installing containers, automatically infer WebUI ports and icons from common patterns (e.g., port 80/443 = web UI, common icon URLs for popular apps). Reduce manual configuration needed.

### 4. Create Unraid plugin (.plg) for easy installation
**Label:** enhancement  
Package the MCP server as an Unraid plugin that can be installed via the Unraid web UI (Plugins tab). Include proper .plg file with metadata, dependencies, and installation scripts.

### 5. Integrate with unraid-management-agent for unified API
**Label:** enhancement  
Combine the template management and installation capabilities with the existing unraid-management-agent to provide a single unified MCP endpoint for all Docker operations. Eliminate the need for two separate MCP servers.

### 6. Create web UI for browsing and installing apps
**Label:** enhancement  
Build a web-based interface for browsing CA catalog, viewing templates, and installing containers. Provide a user-friendly alternative to command-line/MCP tool usage.

### 7. Add template validation before installation
**Label:** enhancement  
Validate template XML structure, required fields, and docker configuration before attempting installation. Catch errors early and provide clear error messages.

### 8. Add rollback capability for failed installations
**Label:** enhancement  
If an installation fails partway through (e.g., container created but not started), automatically clean up partial state. Remove created containers, volumes, and template files on failure.

### 9. Add support for docker-compose based installations
**Label:** enhancement  
Allow installing containers defined in docker-compose.yml files. Parse compose files and convert to Unraid template format or execute directly.

### 10. Add installation history and audit log
**Label:** enhancement  
Track all container installations with timestamps, parameters used, and success/failure status. Provide tools to query installation history and troubleshoot issues.

## GitHub CLI Commands (for reference)

Once authenticated and repository created, use these commands:

```bash
# Issue 1
gh issue create --title "Add dry-run mode for testing installations" \
  --body "Add a \`dry_run\` parameter to install_container and install_from_xml tools..." \
  --label "enhancement"

# Issue 2
gh issue create --title "Add dependency resolution for container installations" \
  --body "Parse template dependencies from CA catalog..." \
  --label "enhancement"

# ... and so on for each issue
```

## Notes

- All issues are labeled as `enhancement`
- Each issue includes acceptance criteria in the full templates
- Issues are ordered by priority (most immediately useful first)
- Some issues may depend on others (e.g., #5 depends on #4 being complete)