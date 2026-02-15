#!/usr/bin/env python3
"""
Sync Hosted OpenClaw project files to Notion
"""

import json
import requests
import time
from pathlib import Path

# Configuration
NOTION_KEY_PATH = Path.home() / ".config" / "notion" / "api_key"
PROJECT_DIR = Path("/home/beno/clawd-cb/memory/projects/hosted-openclaw")
PARENT_PAGE_ID = "3072f241-cd8e-81d5-9cd1-d7b86f2aac17"  # From previous run

def read_notion_key():
    """Read Notion API key from config file"""
    try:
        with open(NOTION_KEY_PATH) as f:
            return f.read().strip()
    except FileNotFoundError:
        print(f"❌ ERROR: Notion API key not found at {NOTION_KEY_PATH}")
        exit(1)

def create_notion_page(api_key, parent_id, title, content):
    """Create a Notion page with markdown content in a code block"""
    
    # Limit content to 2000 chars (Notion API limit for code blocks)
    if len(content) > 1990:
        content = content[:1990] + "\n\n..."
    
    url = "https://api.notion.com/v1/pages"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }
    
    payload = {
        "parent": {"page_id": parent_id},
        "icon": {"type": "emoji", "emoji": "📄"},
        "properties": {
            "title": {
                "title": [{"text": {"content": title}}]
            }
        },
        "children": [
            {
                "object": "block",
                "type": "code",
                "code": {
                    "language": "markdown",
                    "rich_text": [{"text": {"content": content}}]
                }
            }
        ]
    }
    
    response = requests.post(url, headers=headers, json=payload)
    return response.json()

def main():
    api_key = read_notion_key()
    
    print("🚀 Syncing remaining Hosted OpenClaw files to Notion...")
    print(f"   Parent page: {PARENT_PAGE_ID}")
    print()
    
    # Files that still need syncing
    failed_files = [
        "AUDIT.md"
    ]
    
    synced = 0
    errors = 0
    
    for filename in failed_files:
        filepath = PROJECT_DIR / filename
        
        if not filepath.exists():
            print(f"⚠️  File not found: {filename}")
            continue
        
        # Create title from filename
        title = filename.replace(".md", "").replace("-", " ").title()
        
        print(f"Syncing: {title}")
        
        # Read file content
        with open(filepath) as f:
            content = f.read()
        
        # Create page
        result = create_notion_page(api_key, PARENT_PAGE_ID, title, content)
        
        if "id" in result:
            synced += 1
            print(f"  ✅ Created: {result['id']}")
        else:
            errors += 1
            print(f"  ❌ Error: {result.get('message', 'Unknown error')}")
        
        # Rate limit
        time.sleep(0.5)
    
    print()
    print("=" * 40)
    print(f"Sync complete!")
    print(f"Synced: {synced} files")
    print(f"Errors: {errors} files")
    print("=" * 40)
    print()
    print(f"View in Notion: https://notion.so/{PARENT_PAGE_ID}")

if __name__ == "__main__":
    main()
