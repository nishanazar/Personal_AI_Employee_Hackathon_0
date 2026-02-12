# Bronze Tier - Personal AI Employee

This is the Bronze Tier implementation of the Personal AI Employee system.

## Components

- `base_watcher.py` - Abstract base class for all watcher implementations
- `file_system_watcher.py` - File system monitoring component
- `start_watcher.py` - Entry point to start the file system watcher
- `test_watcher.py` - Test script to verify watcher functionality
- `bronze_complete.md` - Bronze tier completion checklist
- `bronze_setup_check.md` - Bronze tier setup verification

## Functionality

The Bronze Tier provides basic file system monitoring capabilities:
- Monitors the Inbox folder for new files
- Creates action items in the Needs_Action folder
- Generates markdown files with content previews
- Runs continuously with configurable check intervals