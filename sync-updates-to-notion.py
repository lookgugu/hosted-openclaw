#!/usr/bin/env python3
"""
Sync updated Hosted OpenClaw files to Notion (including landing page)
"""

import json
import requests
import time
from pathlib import Path

# Configuration
NOTION_KEY_PATH = Path.home() / ".config" / "notion" / "api_key"
PROJECT_DIR = Path("/home/beno/clawd-cb/memory/projects/hosted-openclaw")
PARENT_PAGE_ID = "3072f241-cd8e-81d5-9cd1-d7b86f2aac17"  # Existing parent page

def read_notion_key():
    """Read Notion API key from config file"""
    try:
        with open(NOTION_KEY_PATH) as f:
            return f.read().strip()
    except FileNotFoundError:
        print(f"❌ ERROR: Notion API key not found at {NOTION_KEY_PATH}")
        exit(1)

def create_notion_page(api_key, parent_id, title, content, emoji="📄"):
    """Create a Notion page with markdown content in a code block"""
    
    # Limit content to 1990 chars (Notion API limit for code blocks)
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
        "icon": {"type": "emoji", "emoji": emoji},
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
    
    print("🚀 Syncing Hosted OpenClaw updates to Notion...")
    print(f"   Parent page: {PARENT_PAGE_ID}")
    print()
    
    # New and updated files to sync
    files_to_sync = [
        # New files
        ("PRICING-UPDATE.md", "💰"),
        ("landing-page/README.md", "🚀"),
        ("landing-page/index.html", "🌐"),
        
        # Updated files (re-sync to update content)
        ("README.md", "📘"),
        ("competitive-analysis.md", "📊"),
        ("landing-page-copy.md", "✍️"),
        ("project-plan.md", "📋"),
    ]
    
    synced = 0
    errors = 0
    
    for filename, emoji in files_to_sync:
        filepath = PROJECT_DIR / filename
        
        if not filepath.exists():
            print(f"⚠️  File not found: {filename}")
            continue
        
        # Create title from filename
        if filename == "README.md":
            title = "Hosted OpenClaw - Overview (UPDATED)"
        elif filename == "landing-page/index.html":
            title = "Landing Page - HTML (Live Preview)"
        elif filename == "landing-page/README.md":
            title = "Landing Page - Deploy Guide"
        else:
            title = filename.replace(".md", "").replace("-", " ").title()
            if filename in ["competitive-analysis.md", "landing-page-copy.md", "project-plan.md"]:
                title += " (UPDATED $29 pricing)"
        
        print(f"{emoji} Syncing: {title}")
        
        # Read file content
        with open(filepath) as f:
            content = f.read()
        
        # Create page
        result = create_notion_page(api_key, PARENT_PAGE_ID, title, content, emoji)
        
        if "id" in result:
            synced += 1
            print(f"  ✅ Created: {result['id']}")
        else:
            errors += 1
            error_msg = result.get('message', 'Unknown error')
            print(f"  ❌ Error: {error_msg}")
        
        # Rate limit
        time.sleep(0.5)
    
    print()
    print("=" * 50)
    print(f"Sync complete!")
    print(f"Synced: {synced} files")
    print(f"Errors: {errors} files")
    print("=" * 50)
    print()
    print(f"View in Notion: https://notion.so/{PARENT_PAGE_ID}")
    print()
    print("📌 Note: Old versions of updated files are still in Notion.")
    print("   You can archive or delete them manually if needed.")

if __name__ == "__main__":
    main()
