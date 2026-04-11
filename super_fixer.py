import os
import re

root_dir = os.getcwd()
img_dir = os.path.join(root_dir, 'assets', 'images')

# Mapping for file renames
rename_map = {}

if os.path.exists(img_dir):
    for filename in os.listdir(img_dir):
        old_path = os.path.join(img_dir, filename)
        if os.path.isfile(old_path):
            # Create a safe filename
            new_filename = filename.replace(' ', '_').replace('&', 'and').replace(',', '')
            if new_filename != filename:
                new_path = os.path.join(img_dir, new_filename)
                # Handle duplicates if any
                if os.path.exists(new_path):
                    name, ext = os.path.splitext(new_filename)
                    new_path = os.path.join(img_dir, f"{name}_1{ext}")
                    new_filename = f"{name}_1{ext}"
                
                os.rename(old_path, new_path)
                rename_map[filename] = new_filename
                print(f"Renamed: {filename} -> {new_filename}")

# Update HTML files
def update_all_paths(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. First, fix the folder name in various encodings
    content = content.replace('Website Content', 'images')
    content = content.replace('Website%20Content', 'images')
    
    # 2. Fix the filenames based on our renames
    for old_name, new_name in rename_map.items():
        # Handle both literal and URL-encoded versions of the filename
        old_encoded = old_name.replace(' ', '%20').replace('&', '%26')
        content = content.replace(old_encoded, new_name)
        content = content.replace(old_name, new_name)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

for root, dirs, files in os.walk(root_dir):
    if '.git' in dirs: dirs.remove('.git')
    for file in files:
        if file.endswith('.html'):
            update_all_paths(os.path.join(root, file))

