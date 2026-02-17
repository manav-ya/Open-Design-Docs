import re
import os

def fix_links(filepath):
    if not os.path.exists(filepath):
        print(f"File {filepath} not found.")
        return

    with open(filepath, 'r') as f:
        content = f.read()

    # Regex to match <a> tags with target="_blank"
    # Matches both <a target="_blank"> and <a target=\"_blank\">
    # esc captures the escaping backslashes if any
    pattern = r'(<a [^>]*target=(?P<esc>\\*)"_blank(?P=esc)")(?P<suffix>[^>]*>)'

    def replace_func(match):
        prefix = match.group(1)
        esc = match.group('esc')
        suffix = match.group('suffix')
        full_tag = match.group(0)

        # Check if rel is already present in the tag (before or after target)
        if 'rel=' in full_tag:
            return full_tag

        # Add rel="noopener noreferrer" with appropriate escaping
        return f'{prefix} rel={esc}"noopener noreferrer{esc}"{suffix}'

    new_content = re.sub(pattern, replace_func, content)

    with open(filepath, 'w') as f:
        f.write(new_content)

    print(f"Processed {filepath}")

if __name__ == "__main__":
    fix_links('index.html')
