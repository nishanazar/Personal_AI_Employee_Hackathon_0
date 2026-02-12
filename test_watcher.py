#!/usr/bin/env python3
"""
Test script to verify the file system watcher functionality
This runs one check cycle instead of continuous monitoring.
"""

import sys
import os
from pathlib import Path
from datetime import datetime

# Add the vault directory to the path so we can import the watcher modules
vault_path = Path(__file__).parent
sys.path.insert(0, str(vault_path))

from file_system_watcher import FileSystemWatcher


def test_watcher_once():
    print("Testing File System Watcher...")
    print(f"Vault path: {vault_path}")
    print(f"Inbox path: {vault_path / 'Inbox'}")
    
    # Create a temporary watcher instance
    # We'll bypass the initialization of processed_files to simulate a fresh start
    watcher = FileSystemWatcher(
        vault_path=str(vault_path),
        watch_folder="Inbox",
        check_interval=30
    )
    
    # Reset processed_files to test detection of all files in Inbox
    watcher.processed_files = set()
    
    # Perform one check
    print("\nPerforming one check for new files...")
    new_items = watcher.check_for_updates()
    
    if new_items:
        print(f"Found {len(new_items)} new item(s):")
        for item in new_items:
            print(f"  - {item['file_path'].name} ({item['size']} bytes)")
            
        print("\nCreating action files...")
        for item in new_items:
            action_file = watcher.create_action_file(item)
            print(f"  Created: {action_file.name}")
    else:
        print("No new files detected.")
    
    print("\nTest completed.")


if __name__ == "__main__":
    test_watcher_once()