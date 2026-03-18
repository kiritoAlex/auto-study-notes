
#!/usr/bin/env python3
"""Archive knowledge points to organized study notes."""

import argparse
import os
from datetime import datetime
from pathlib import Path

def archive_knowledge(category: str, topic: str, content: str, base_dir: str = "~/study-notes"):
    """Archive knowledge to categorized markdown files."""
    # Expand home directory
    base_path = Path(base_dir).expanduser()
    category_path = base_path / category
    category_path.mkdir(parents=True, exist_ok=True)
    
    # Generate filename
    date_str = datetime.now().strftime("%Y-%m-%d")
    filename = f"{date_str}-{topic.lower().replace(' ', '-')}.md"
    file_path = category_path / filename
    
    # Format content
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    if file_path.exists():
        # Append to existing file
        with open(file_path, 'a', encoding='utf-8') as f:
            f.write(f"\n\n---\n\n## Update: {timestamp}\n\n{content}\n")
        print(f"✓ Appended to: {file_path}")
    else:
        # Create new file
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(f"# {topic}\n\n")
            f.write(f"**Date**: {date_str}\n")
            f.write(f"**Category**: {category}\n\n")
            f.write(f"---\n\n{content}\n")
        print(f"✓ Created: {file_path}")
    
    return str(file_path)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Archive knowledge points")
    parser.add_argument("--category", required=True, help="Knowledge category")
    parser.add_argument("--topic", required=True, help="Topic name")
    parser.add_argument("--content", required=True, help="Knowledge content")
    parser.add_argument("--base-dir", default="~/study-notes", help="Base directory")
    
    args = parser.parse_args()
    archive_knowledge(args.category, args.topic, args.content, args.base_dir)
