import re

def main():
    with open('index.html', 'r') as f:
        content = f.read()

    # 1. Fix target="_blank" links
    link_pattern = r'(<a [^>]*target=((\\?))"_blank\2")([^>]*>)'

    def link_repl(m):
        full_tag = m.group(0)
        if 'rel=' in full_tag:
            return full_tag
        backslash = m.group(2)
        rel_attr = f' rel={backslash}"noopener noreferrer{backslash}"'
        return m.group(1) + rel_attr + m.group(4)

    content = re.sub(link_pattern, link_repl, content)

    # 2. Fix sidebar-button
    sidebar_pattern = r'(<button [^>]*class=((\\?))"[^">]*sidebar-button\2"[^>]*)(>)'

    def sidebar_repl(m):
        full_tag = m.group(0)
        if 'aria-label=' in full_tag:
            return full_tag
        backslash = m.group(2)
        attrs = f' aria-label={backslash}"Open sidebar{backslash}" title={backslash}"Open sidebar{backslash}"'
        return m.group(1) + attrs + m.group(4)

    content = re.sub(sidebar_pattern, sidebar_repl, content)

    # 3. Fix backdrop
    backdrop_pattern = r'(<button [^>]*class=((\\?))"[^">]*backdrop\2"[^>]*)(>)'

    def backdrop_repl(m):
        full_tag = m.group(0)
        if 'aria-label=' in full_tag:
            return full_tag
        backslash = m.group(2)
        attrs = f' aria-label={backslash}"Close sidebar{backslash}" title={backslash}"Close sidebar{backslash}"'
        return m.group(1) + attrs + m.group(4)

    content = re.sub(backdrop_pattern, backdrop_repl, content)

    with open('index.html', 'w') as f:
        f.write(content)

if __name__ == '__main__':
    main()
