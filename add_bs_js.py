import os
import glob
import re

template_dir = r"c:\Users\moham\OneDrive\Desktop\a114 03\templates"
files = glob.glob(os.path.join(template_dir, '*.html'))
bs_script = '<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>\n</body>'

for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    if 'bootstrap.bundle.min.js' not in content:
        # Replace the closing body tag with the script and the closing body tag
        new_content = re.sub(r'</body>', bs_script, content, flags=re.IGNORECASE)
        with open(f, 'w', encoding='utf-8') as file:
            file.write(new_content)
        print("Added Bootstrap JS to:", f)
