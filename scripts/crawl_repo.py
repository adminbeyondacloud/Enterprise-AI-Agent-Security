"""Crawl a repo into a single file for pasting into an LLM."""
import os, sys

EXTS = {'.py', '.js', '.ts', '.jsx', '.tsx', '.go', '.rs', '.java', '.rb',
        '.c', '.cpp', '.h', '.cs', '.php', '.swift', '.kt', '.sql', '.html',
        '.css', '.md', '.txt', '.yaml', '.yml', '.json', '.toml'}
SKIP_DIRS = {'.git', 'node_modules', '__pycache__', 'venv', '.venv', 'dist',
             'build', 'test', 'tests'}

def crawl(root):
    out = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for f in sorted(filenames):
            if os.path.splitext(f)[1] in EXTS:
                rel = os.path.relpath(os.path.join(dirpath, f), root)
                try:
                    text = open(os.path.join(dirpath, f), encoding='utf-8').read()
                except (UnicodeDecodeError, PermissionError):
                    continue
                out.append(f"{'='*60}\nFile: {rel}\n{'='*60}\n{text}\n")
    return '\n'.join(out)

if __name__ == '__main__':
    root = sys.argv[1] if len(sys.argv) > 1 else '.'
    result = crawl(root)
    if len(sys.argv) > 2:
        open(sys.argv[2], 'w', encoding='utf-8').write(result)
        print(f"Wrote {len(result):,} chars to {sys.argv[2]}")
    else:
        print(result)
