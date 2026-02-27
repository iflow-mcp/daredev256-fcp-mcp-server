#!/usr/bin/env python3
"""Entry point for iflow-mcp_daredev256-fcp-mcp-server"""
import sys
import os

# Add the package directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from server import main_sync

if __name__ == "__main__":
    main_sync()
