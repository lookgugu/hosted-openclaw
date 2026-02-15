#!/bin/bash
# Sync Hosted OpenClaw project files to Notion

NOTION_KEY=$(cat ~/.config/notion/api_key 2>/dev/null || echo "")
PROJECT_DIR="/home/beno/clawd-cb/memory/projects/hosted-openclaw"

# Parent page ID for CB Synced Docs
DOCS_PARENT="2fc2f241-cd8e-81a8-853a-dd0e85458403"

if [ -z "$NOTION_KEY" ]; then
  echo "ERROR: No Notion API key found at ~/.config/notion/api_key"
  exit 1
fi

# Function to escape JSON strings
escape_json() {
  local str="$1"
  # Replace \ with \\, " with \", newlines with \n
  echo "$str" | sed 's/\\/\\\\/g' | sed 's/"/\\"/g' | tr '\n' '\\' | sed 's/\\/\\n/g'
}

# Function to create Notion page with markdown content
create_page() {
  local parent_id="$1"
  local title="$2"
  local filepath="$3"
  
  # Read file content (limit to 1800 chars)
  content=$(head -c 1800 "$filepath")
  
  # Escape for JSON
  title_esc=$(escape_json "$title")
  content_esc=$(escape_json "$content")
  
  # Create page with code block containing markdown
  response=$(curl -s -X POST "https://api.notion.com/v1/pages" \
    -H "Authorization: Bearer $NOTION_KEY" \
    -H "Notion-Version: 2022-06-28" \
    -H "Content-Type: application/json" \
    -d "{
      \"parent\": {\"page_id\": \"$parent_id\"},
      \"icon\": {\"type\": \"emoji\", \"emoji\": \"📄\"},
      \"properties\": {
        \"title\": {
          \"title\": [{\"text\": {\"content\": \"$title_esc\"}}]
        }
      },
      \"children\": [
        {
          \"object\": \"block\",
          \"type\": \"code\",
          \"code\": {
            \"language\": \"markdown\",
            \"rich_text\": [{\"text\": {\"content\": \"$content_esc\"}}]
          }
        }
      ]
    }")
  
  echo "$response"
}

echo "🚀 Syncing Hosted OpenClaw files to Notion..."
echo ""

# First, create parent page for "Hosted OpenClaw" project
echo "Creating parent page: Hosted OpenClaw"
parent_response=$(create_page "$DOCS_PARENT" "Hosted OpenClaw - Business Plan" "$PROJECT_DIR/README.md")
project_parent_id=$(echo "$parent_response" | grep -o '"id":"[^"]*"' | head -1 | cut -d'"' -f4)

if [ -z "$project_parent_id" ]; then
  echo "❌ Failed to create parent page"
  echo "Response: $parent_response"
  exit 1
fi

echo "✅ Created parent page: $project_parent_id"
echo ""

# Now sync all other files as children of this page
synced=0
errors=0

for file in "$PROJECT_DIR"/*.md; do
  filename=$(basename "$file")
  
  # Skip README and sync script
  if [ "$filename" = "README.md" ] || [ "$filename" = "sync-to-notion.sh" ]; then
    continue
  fi
  
  # Extract title from filename (capitalize words)
  title=$(echo "$filename" | sed 's/\.md$//' | sed 's/-/ /g')
  
  echo "Syncing: $title"
  
  response=$(create_page "$project_parent_id" "$title" "$file")
  page_id=$(echo "$response" | grep -o '"id":"[^"]*"' | head -1 | cut -d'"' -f4)
  
  if [ -n "$page_id" ]; then
    synced=$((synced + 1))
    echo "  ✅ Created"
  else
    errors=$((errors + 1))
    echo "  ❌ Error"
  fi
  
  # Rate limit: wait 0.5s between requests
  sleep 0.5
done

echo ""
echo "================================"
echo "Sync complete!"
echo "Synced: $synced files"
echo "Errors: $errors files"
echo "================================"
echo ""
echo "View in Notion: https://notion.so/$project_parent_id"
