import os
import glob
import re

template_dir = r"c:\Users\moham\OneDrive\Desktop\a114 03\templates"
files = glob.glob(os.path.join(template_dir, '*.html'))

for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # Use regex to find any version of style.css cache buster and update it to v=3.0
    new_content = re.sub(r'style\.css(\?v=\d+\.\d+)?', 'style.css?v=3.0', content)
    
    with open(f, 'w', encoding='utf-8') as file:
        file.write(new_content)
    print("Updated cache bust in:", f)
