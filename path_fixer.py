import os
import re

root_dir = os.getcwd()

def update_paths(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace "Treatments service/" with "treatments-details/"
    content = content.replace('Treatments service/', 'treatments-details/')
    content = content.replace('Treatments%%20service/', 'treatments-details/')
    
    # Replace "assets/Website Content/" or "assets/Website%20Content/" with "assets/images/"
    # We need to handle various encodings
    content = content.replace('assets/Website Content/', 'assets/images/')
    content = content.replace('assets/Website%%20Content/', 'assets/images/')
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

for root, dirs, files in os.walk(root_dir):
    if '.git' in dirs: dirs.remove('.git')
    for file in files:
        if file.endswith('.html'):
            update_paths(os.path.join(root, file))
