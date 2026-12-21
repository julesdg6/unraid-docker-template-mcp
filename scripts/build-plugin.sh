#!/bin/bash
# Build Unraid plugin package for Docker Template MCP

set -e

VERSION="1.0.0"
PLUGIN_NAME="unraid-docker-template-mcp"
BUILD_DIR="/tmp/${PLUGIN_NAME}-build"

echo "Building ${PLUGIN_NAME} v${VERSION}..."

# Clean build directory
rm -rf "${BUILD_DIR}"
mkdir -p "${BUILD_DIR}/usr/local/emhttp/plugins/docker-template-mcp"

# Copy plugin files
cp -r src/* "${BUILD_DIR}/usr/local/emhttp/plugins/docker-template-mcp/"
cp requirements.txt "${BUILD_DIR}/usr/local/emhttp/plugins/docker-template-mcp/"

# Create default config
cat > "${BUILD_DIR}/docker-template-mcp.cfg" << 'CONFIG'
PORT="8044"
ENABLED="true"
CONFIG

# Copy config to build dir
cp "${BUILD_DIR}/docker-template-mcp.cfg" "${BUILD_DIR}/usr/local/emhttp/plugins/docker-template-mcp/"

# Create plugin package (tar.gz)
cd "${BUILD_DIR}"
tar -czf "/home/julesd/${PLUGIN_NAME}.plg" .

echo "Plugin built: /home/julesd/${PLUGIN_NAME}.plg"
echo "Copy to Unraid: scp /home/julesd/${PLUGIN_NAME}.plg root@192.168.1.64:/boot/config/plugins/"