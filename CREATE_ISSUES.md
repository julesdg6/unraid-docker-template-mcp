# Creating GitHub Issues

GitHub CLI is not authenticated, so I've created issue templates in the `issues/` directory. Here's how to create them:

## Option 1: Manual Creation (Recommended)

1. **Create the repository:**
   - Go to https://github.com/new
   - Name: `unraid-docker-template-mcp`
   - Description: "MCP server for managing Unraid Docker templates and installing containers"
   - Public
   - Click "Create repository"

2. **Push the code:**
   ```bash
   cd /home/julesd/unraid-docker-template-mcp
   git remote add origin https://github.com/julesdg6/unraid-docker-template-mcp.git
   git push -u origin main
   ```

3. **Create issues manually:**
   - Go to the Issues tab
   - Click "New issue"
   - Copy content from each file in `issues/` directory
   - Add label: `enhancement`

## Option 2: Using GitHub CLI (after authentication)

1. **Authenticate:**
   ```bash
   gh auth login
   ```

2. **Create repository:**
   ```bash
   gh repo create julesdg6/unraid-docker-template-mcp --public --description "MCP server for managing Unraid Docker templates and installing containers"
   ```

3. **Push code:**
   ```bash
   git push -u origin main
   ```

4. **Create issues:**
   ```bash
   # Issue 1: Dry-run mode
   gh issue create --title "Add dry-run mode for testing installations" \
     --body-file issues/01-dry-run-mode.md \
     --label "enhancement"
   
   # Issue 2: Dependency resolution
   gh issue create --title "Add dependency resolution for container installations" \
     --body-file issues/02-dependency-resolution.md \
     --label "enhancement"
   
   # Issue 3: Auto icon/WebUI inference
   gh issue create --title "Add automatic icon/WebUI inference during installation" \
     --body-file issues/03-auto-icon-webui-inference.md \
     --label "enhancement"
   
   # Issue 4: Unraid plugin
   gh issue create --title "Create Unraid plugin (.plg) for easy installation" \
     --body-file issues/04-unraid-plugin.md \
     --label "enhancement"
   
   # Issue 5: Unified API integration
   gh issue create --title "Integrate with unraid-management-agent for unified API" \
     --body-file issues/05-unified-api-integration.md \
     --label "enhancement"
   
   # Issue 6: Web UI
   gh issue create --title "Create web UI for browsing and installing apps" \
     --body-file issues/06-web-ui.md \
     --label "enhancement"
   
   # Issue 7: Template validation
   gh issue create --title "Add template validation before installation" \
     --body-file issues/07-template-validation.md \
     --label "enhancement"
   
   # Issue 8: Rollback capability
   gh issue create --title "Add rollback capability for failed installations" \
     --body-file issues/08-rollback-capability.md \
     --label "enhancement"
   
   # Issue 9: Docker-compose support
   gh issue create --title "Add support for docker-compose based installations" \
     --body-file issues/09-docker-compose-support.md \
     --label "enhancement"
   
   # Issue 10: Installation history
   gh issue create --title "Add installation history and audit log" \
     --body-file issues/10-installation-history.md \
     --label "enhancement"
   ```

## Issue List

All 10 issues are ready to create:

1. **Add dry-run mode for testing installations** - `issues/01-dry-run-mode.md`
2. **Add dependency resolution for container installations** - `issues/02-dependency-resolution.md`
3. **Add automatic icon/WebUI inference during installation** - `issues/03-auto-icon-webui-inference.md`
4. **Create Unraid plugin (.plg) for easy installation** - `issues/04-unraid-plugin.md`
5. **Integrate with unraid-management-agent for unified API** - `issues/05-unified-api-integration.md`
6. **Create web UI for browsing and installing apps** - `issues/06-web-ui.md`
7. **Add template validation before installation** - `issues/07-template-validation.md`
8. **Add rollback capability for failed installations** - `issues/08-rollback-capability.md`
9. **Add support for docker-compose based installations** - `issues/09-docker-compose-support.md`
10. **Add installation history and audit log** - `issues/10-installation-history.md`

## Notes

- All issues are labeled as `enhancement`
- Each issue includes acceptance criteria
- Issues are ordered by priority (most immediately useful first)
- Some issues may depend on others (e.g., #5 depends on #4 being complete)

## Quick Start

Once you've authenticated with GitHub:

```bash
cd /home/julesd/unraid-docker-template-mcp

# Create repo and push
gh repo create julesdg6/unraid-docker-template-mcp --public
git push -u origin main

# Create all issues
for file in issues/[0-9]*.md; do
  title=$(head -1 "$file" | sed 's/^# //')
  gh issue create --title "$title" --body-file "$file" --label "enhancement"
done
```

This will create all 10 issues automatically!
