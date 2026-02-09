import os
import sys
import math
import argparse
import fnmatch
import re
import hashlib
import subprocess
import time
from datetime import datetime
from collections import defaultdict, Counter

try:
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich.progress import BarColumn, Progress, TextColumn, SpinnerColumn
    from rich.tree import Tree
    from rich import box
    from rich.text import Text
    from rich.syntax import Syntax
except ImportError:
    print("Error: This version requires the 'rich' library.")
    print("Please run: pip install rich")
    sys.exit(1)

# ==============================================================================
# CONFIGURATION
# ==============================================================================

DEFAULT_MAX_SIZE = 500 * 1024  # Increased default for larger bundles
TOKEN_WARNING_THRESHOLD = 128000
DEFAULT_OUTPUT_NAME = 'codebase_bundled.md'
DEFAULT_LIMIT = 15

# Default Ignores (Fallbacks if no .gitignore)
DEFAULT_IGNORE_DIRS = {
    '.git', '__pycache__', 'venv', '.venv', 'env', 'node_modules', 
    '.idea', '.vscode', 'build', 'dist', 'egg-info', 
    '.pytest_cache', 'bin', 'obj', 'target', '.ipynb_checkpoints',
    '.mypy_cache', '.coverage'
}

DEFAULT_IGNORE_FILES = {
    '.env', '.DS_Store', 'Thumbs.db', '*.lock', 'package-lock.json', 
    'yarn.lock', 'poetry.lock', '*.pyc', '*.exe', '*.dll', '*.so', 
    '*.dylib', '*.class', 'id_rsa', '*.pem', 'secrets.yaml',
    '*.csv', '*.dat', '*.db', '*.sqlite', '*.parquet', '*.xlsx', 
    '*.zip', '*.tar', '*.gz', '*.png', '*.jpg', '*.jpeg', '*.gif', 
    '*.ico', '*.pdf', '.gitignore'
}

# Categories & Subcategories
CAT_SOURCE = "Source"
CAT_CONFIG = "Config"
CAT_DOCS   = "Docs"
CAT_TEST   = "Tests"
CAT_OTHER  = "Other"

CATEGORY_ORDER = [CAT_SOURCE, CAT_TEST, CAT_CONFIG, CAT_DOCS, CAT_OTHER]

# Extension Mapping: Ext -> (Category, Subcategory)
EXT_MAP = {
    # Python
    '.py': (CAT_SOURCE, 'Python'),
    
    # Web / JS
    '.js': (CAT_SOURCE, 'Web'), '.jsx': (CAT_SOURCE, 'Web'),
    '.ts': (CAT_SOURCE, 'Web'), '.tsx': (CAT_SOURCE, 'Web'),
    '.html': (CAT_SOURCE, 'Web'), '.css': (CAT_SOURCE, 'Web'),
    '.scss': (CAT_SOURCE, 'Web'), '.vue': (CAT_SOURCE, 'Web'),
    
    # Low Level
    '.c': (CAT_SOURCE, 'Native'), '.cpp': (CAT_SOURCE, 'Native'),
    '.h': (CAT_SOURCE, 'Native'), '.rs': (CAT_SOURCE, 'Native'),
    '.go': (CAT_SOURCE, 'Native'),
    
    # Config / Data
    '.ini': (CAT_CONFIG, 'Settings'), '.json': (CAT_CONFIG, 'Data'),
    '.yaml': (CAT_CONFIG, 'Settings'), '.yml': (CAT_CONFIG, 'Settings'),
    '.toml': (CAT_CONFIG, 'Settings'), '.xml': (CAT_CONFIG, 'Data'),
    '.dockerfile': (CAT_CONFIG, 'Infrastructure'), 'makefile': (CAT_CONFIG, 'Build'),
    '.gitignore': (CAT_CONFIG, 'Git'), '.conf': (CAT_CONFIG, 'Settings'),
    
    # Docs
    '.md': (CAT_DOCS, 'Markdown'), '.txt': (CAT_DOCS, 'Text'),
    '.rst': (CAT_DOCS, 'ReST'), 'license': (CAT_DOCS, 'Legal'),
    
    # Shell
    '.sh': (CAT_SOURCE, 'Shell'), '.bat': (CAT_SOURCE, 'Shell')
}

console = Console()

# ==============================================================================
# HELPER CLASSES
# ==============================================================================

class FileInfo:
    def __init__(self, path, root):
        self.abs_path = path
        self.rel_path = os.path.relpath(path, root)
        self.name = os.path.basename(path)
        self.ext = os.path.splitext(path)[1].lower()
        self.size = os.path.getsize(path)
        self.category, self.subcategory = self._classify()
        
        # Content Analysis
        self.content = ""
        self.is_binary = False
        self.lines = 0
        self.sloc = 0
        self.loc_comments = 0
        self.docstring = ""
        self.imports = []
        self.todos = []
        self.hash = ""
        
        # Git Metadata
        self.last_modified = 0
        self.last_commit_msg = ""
        self.last_author = ""
        
        self._analyze_content()
        self._fetch_git_info(root)

    def _classify(self):
        # Special case for tests
        if 'test' in self.name.lower() or 'test' in self.rel_path.split(os.sep):
            return (CAT_TEST, 'Unit/Integration')
            
        return EXT_MAP.get(self.ext, (CAT_OTHER, 'Misc'))

    def _analyze_content(self):
        try:
            with open(self.abs_path, 'rb') as f:
                raw = f.read()
                if b'\0' in raw[:1024]:
                    self.is_binary = True
                    return
                
                # Calculate Hash
                self.hash = hashlib.sha256(raw).hexdigest()[:8]
                
                self.content = raw.decode('utf-8', errors='replace')
                lines = self.content.splitlines()
                self.lines = len(lines)
                
                # Language specific parsing
                comment_char = '#' if self.ext in ['.py', '.sh', '.rb', '.yaml', '.yml'] else '//'
                
                # Basic SLOC & Comment counting
                for line in lines:
                    s = line.strip()
                    if not s: continue
                    if s.startswith(comment_char):
                        self.loc_comments += 1
                    else:
                        self.sloc += 1
                        
                    # Debt Scanner
                    if 'TODO' in s: self.todos.append((lines.index(line)+1, s, 'TODO'))
                    elif 'FIXME' in s: self.todos.append((lines.index(line)+1, s, 'FIXME'))
                    elif 'HACK' in s: self.todos.append((lines.index(line)+1, s, 'HACK'))

                # Docstring Extraction (Python)
                if self.ext == '.py':
                    match = re.search(r'^["""].*?["""].*?', self.content, re.DOTALL | re.MULTILINE)
                    if match:
                        self.docstring = " ".join(match.group(1).split()).strip()
                    
                    # Import detection
                    self.imports = re.findall(r'^(?:from|import)\s+([\w\.]+)', self.content, re.MULTILINE)
                
                # Header extraction (Generic)
                elif self.lines > 0 and self.content.startswith(comment_char):
                    # Take first chunk of comments as description
                    desc_lines = []
                    for line in lines:
                        if line.strip().startswith(comment_char):
                            desc_lines.append(line.strip().lstrip(comment_char).strip())
                        else:
                            break
                    self.docstring = " ".join(desc_lines[:3]) # Limit to 3 lines

        except Exception as e:
            self.is_binary = True # Treat read errors as binary/skip

    def _fetch_git_info(self, root):
        if not os.path.exists(os.path.join(root, '.git')): return
        try:
            # Last modified timestamp
            self.last_modified = os.path.getmtime(self.abs_path)
            
            # Last commit info
            cmd = ['git', 'log', '-1', '--format=%an|%s', '--', self.name]
            # Execute in the file's directory to ensure relative paths work or just use CWD if root
            result = subprocess.run(cmd, capture_output=True, text=True, cwd=os.path.dirname(self.abs_path))
            if result.returncode == 0 and result.stdout.strip():
                parts = result.stdout.strip().split('|', 1)
                if len(parts) == 2:
                    self.last_author = parts[0]
                    self.last_commit_msg = parts[1]
        except: pass

# ==============================================================================
# LOGIC & ANALYSIS
# ==============================================================================

def load_gitignore_patterns(root):
    patterns = []
    gitignore_path = os.path.join(root, '.gitignore')
    if os.path.exists(gitignore_path):
        try:
            with open(gitignore_path, 'r') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#'):
                        patterns.append(line)
        except: pass
    patterns.append('.gitignore')
    patterns.append(DEFAULT_OUTPUT_NAME)
    return patterns

def is_ignored(rel_path, name, patterns):
    # 1. Check default ignores
    if name in DEFAULT_IGNORE_DIRS: return True
    if any(fnmatch.fnmatch(name, p) for p in DEFAULT_IGNORE_FILES): return True
    
    # 2. Check gitignore patterns
    for p in patterns:
        if p.endswith('/'):
            p_dir = p[:-1]
            if '/' not in p_dir:
                if fnmatch.fnmatch(name, p_dir): return True
            if fnmatch.fnmatch(rel_path, p_dir): return True
            if rel_path.startswith(p_dir + os.sep): return True
        elif '/' not in p:
            if fnmatch.fnmatch(name, p): return True
        else:
            if fnmatch.fnmatch(rel_path, p): return True
            if rel_path.startswith(p + os.sep): return True
    return False

def scan_codebase(args):
    files = []
    skipped_count = 0
    total_size = 0
    
    ignore_patterns = load_gitignore_patterns(args.root)
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TextColumn("{task.completed} files"),
    ) as progress:
        task = progress.add_task("[green]Analyzing codebase...", total=None)
        
        for dirpath, dirnames, filenames in os.walk(args.root):
            rel_dir = os.path.relpath(dirpath, args.root)
            if rel_dir == ".": rel_dir = ""
            
            # Filter directories
            for d in list(dirnames):
                d_rel_path = os.path.join(rel_dir, d)
                if is_ignored(d_rel_path, d, ignore_patterns):
                    dirnames.remove(d)
            
            for f in filenames:
                rel_path = os.path.join(rel_dir, f)
                if is_ignored(rel_path, f, ignore_patterns): continue
                
                full_path = os.path.join(dirpath, f)
                
                # Check Size
                try: size = os.path.getsize(full_path)
                except: continue
                
                if size > args.max_size:
                    skipped_count += 1
                    continue
                
                # Create FileInfo Object (performs analysis)
                fi = FileInfo(full_path, args.root)
                
                if fi.is_binary:
                    skipped_count += 1
                    continue
                    
                files.append(fi)
                total_size += size
                progress.update(task, advance=1)
                
    return files, skipped_count, total_size

def get_tree_str(files, root_name="Project Root"):
    tree = Tree(f"[bold blue]{root_name}[/]")
    
    # Build hierarchy dict
    hierarchy = {}
    for f in files:
        parts = f.rel_path.split(os.sep)
        curr = hierarchy
        for part in parts[:-1]:
            if part not in curr: curr[part] = {}
            curr = curr[part]
        curr[parts[-1]] = f
        
    def add_nodes(node, structure):
        for name, item in sorted(structure.items(), key=lambda x: (isinstance(x[1], dict), x[0])):
            if isinstance(item, dict):
                sub_node = node.add(f"[bold cyan]{name}/[/]")
                add_nodes(sub_node, item)
            else: # FileInfo object
                size_str = get_size_str(item.size)
                node.add(f"[green]{name}[/] [dim]({size_str})[/]")
                
    add_nodes(tree, hierarchy)
    return tree

def get_text_tree(files):
    # Quick text-based tree generator for Markdown
    output = []
    hierarchy = {}
    for f in files:
        parts = f.rel_path.split(os.sep)
        curr = hierarchy
        for part in parts[:-1]:
            if part not in curr: curr[part] = {}
            curr = curr[part]
        curr[parts[-1]] = f.size # leaf

    def recursive_print(struct, prefix=""):
        items = sorted(struct.items(), key=lambda x: (isinstance(x[1], dict), x[0]))
        for i, (name, val) in enumerate(items):
            is_last = (i == len(items) - 1)
            connector = "└── " if is_last else "├── "
            if isinstance(val, dict):
                output.append(f"{prefix}{connector}{name}/")
                new_prefix = prefix + ("    " if is_last else "│   ")
                recursive_print(val, new_prefix)
            else:
                output.append(f"{prefix}{connector}{name}")
    
    recursive_print(hierarchy)
    return "\n".join(output)

def get_size_str(size_bytes):
    if size_bytes == 0: return "0 B"
    size_name = ("B", "KB", "MB", "GB")
    i = int(math.floor(math.log(size_bytes, 1024)))
    p = math.pow(1024, i)
    s = round(size_bytes / p, 1)
    return f"{s}{size_name[i]}"

# ==============================================================================
# MARKDOWN GENERATION
# ==============================================================================

def generate_markdown(files, args, skipped_count, total_size):
    files.sort(key=lambda x: x.size, reverse=True)
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(args.output, 'w', encoding='utf-8') as f:
        # 1. Header
        f.write(f"# Codebase Bundle\n")
        f.write(f"**Root:** `{os.path.abspath(args.root)}`\n\n")
        f.write(f"**Generated:** {timestamp}\n")
        f.write(f"**Files:** {len(files)} | **Total Size:** {get_size_str(total_size)} | **Skipped:** {skipped_count}\n\n")
        
        # 2. Directory Tree
        f.write("## 1. Project Structure\n```text\n")
        f.write(get_text_tree(files))
        f.write("\n```\n\n")
        
        # 3. Enhanced Manifest (Table of Contents)
        f.write("## 2. Manifest & Metrics\n")
        f.write("Ordered by size (descending).\n\n")
        f.write("| File | Cat | Size | LOC | SLOC | Imports | Last Modified | Desc/Hash |\n")
        f.write("|---|---|---|---|---|---|---|---|")
        
        for fi in files:
            name_link = f"[{fi.rel_path}](#file-{fi.rel_path.replace('/', '-').replace('.', '-').lower()})"
            imp_count = len(fi.imports) if fi.imports else "-"
            mod_time = datetime.fromtimestamp(fi.last_modified).strftime("%Y-%m-%d") if fi.last_modified else "-"
            
            # Shorten description
            desc = fi.docstring[:50] + "..." if len(fi.docstring) > 50 else fi.docstring
            if not desc: desc = f"`{fi.hash}`"
            
            f.write(f"| {name_link} | {fi.category} / {fi.subcategory} | {get_size_str(fi.size)} | {fi.lines} | {fi.sloc} | {imp_count} | {mod_time} | {desc} |\n")
        
        f.write("\n")
        
        # 4. Technical Debt Report (New Feature)
        all_todos = []
        for fi in files:
            for line_no, content, tag in fi.todos:
                all_todos.append((fi.rel_path, line_no, content, tag))
                
        if all_todos:
            f.write("## 3. Technical Debt Report\n")
            f.write("| File | Line | Type | Content |\n")
            f.write("|---|---|---|---|")
            for path, line, content, tag in all_todos:
                clean_content = content.replace('|', '\\|').strip()[:60]
                f.write(f"| `{path}` | {line} | **{tag}** | {clean_content} |\n")
            f.write("\n")

        # 5. File Content
        f.write("## 4. File Contents\n")
        for fi in files:
            anchor = f"file-{fi.rel_path.replace('/', '-').replace('.', '-').lower()}"
            f.write(f"---\n")
            f.write(f"### <a id='{anchor}'></a>File: `{fi.rel_path}`\n")
            f.write(f"> **Type:** {fi.category} / {fi.subcategory}\n")
            if fi.last_commit_msg:
                f.write(f"> **Last Commit:** {fi.last_commit_msg} ({fi.last_author})\n")
            if fi.docstring:
                f.write(f"> **Description:** {fi.docstring}\n")
            if fi.imports:
                f.write(f"> **Imports:** `{', '.join(fi.imports[:5])}{'...' if len(fi.imports)>5 else ''}`\n")
            
            f.write(f"\n```{fi.ext.replace('.', '')}\n")
            f.write(fi.content)
            f.write("\n```\n\n")

    return len(files), total_size

# ==============================================================================
# VISUAL COMPONENTS & INTERACTIVE
# ==============================================================================

RAINBOW_HEX = [
    "#FF0000", "#FF5500", "#FFAA00", "#FFFF00", "#AAFF00", 
    "#55FF00", "#00FF00", "#00FF55", "#00FFAA", "#00FFFF", 
    "#00AAFF", "#0055FF", "#0000FF", "#5500FF", "#AA00FF",
    "#FF00FF", "#FF00AA", "#FF0055", "#FFFFFF", "#888888"
]

CAT_HEX = {
    CAT_SOURCE: "#00FFFF", # Cyan
    CAT_TEST:   "#FF00FF", # Magenta
    CAT_CONFIG: "#FF8800", # Orange
    CAT_DOCS:   "#00FF00", # Green
    CAT_OTHER:  "#666666"  # Grey
}

def generate_bar_string(segments, width):
    if width < 5: return ""
    total_val = sum(s[0] for s in segments)
    if total_val == 0: return ""
    
    bar_str = ""
    chars_used = 0
    for i, (val, color_hex) in enumerate(segments):
        is_last = (i == len(segments) - 1)
        w = width - chars_used if is_last else int((val / total_val) * width)
        if w > 0:
            bar_str += f"[{color_hex}]" + ("█" * w) + "[/]"
            chars_used += w
    return bar_str

def draw_dashboard(files, limit):
    if not files: return
    total_size = sum(f.size for f in files)
    
    # Sort & Slice
    sorted_files = sorted(files, key=lambda x: x.size, reverse=True)
    top_x = sorted_files[:limit]
    top_x_size = sum(f.size for f in top_x)
    other_size = total_size - top_x_size
    
    term_width = console.size.width
    bar_width = term_width - 6 # slightly narrower to fit panel padding
    if bar_width < 10: bar_width = 10

    # --- CHART 1: MASS (Top N vs Rest) ---
    pct_top = int((top_x_size / total_size) * 100) if total_size else 0
    seg_mass = [(top_x_size, "bold red"), (other_size, "bold blue")]
    bar_mass = generate_bar_string(seg_mass, bar_width)
    lbl_mass = Text(f"1. Mass: Top {limit} ({pct_top}%) vs Rest", style="bold white")

    # --- CHART 2: SPECTRUM (Relative size of Top N segments) ---
    seg_spec = []
    for i, f in enumerate(top_x):
        hex_col = RAINBOW_HEX[i % len(RAINBOW_HEX)]
        seg_spec.append((f.size, hex_col))
    bar_spec = generate_bar_string(seg_spec, bar_width)
    lbl_spec = Text(f"2. Spectrum: Relative sizes of Top {limit}", style="bold white")

    # --- RENDER CHARTS ---
    grid = Table.grid(padding=(0, 0))
    grid.add_column(justify="left")
    grid.add_row(lbl_mass)
    grid.add_row(bar_mass)
    grid.add_row(Text(" ")) 
    grid.add_row(lbl_spec)
    grid.add_row(bar_spec)
    
    # --- CHART 3: INDIVIDUAL BARS (Standalone) ---
    if top_x:
        grid.add_row(Text(" "))
        grid.add_row(Text(f"3. Relative Sizes (Top {limit})", style="bold white"))
        max_val = top_x[0].size
        for i, f in enumerate(top_x):
            hex_col = RAINBOW_HEX[i % len(RAINBOW_HEX)]
            fill = int((f.size / max_val) * bar_width)
            if fill == 0 and f.size > 0: fill = 1
            naked_bar = f"[{hex_col}]{'█' * fill}[/]"
            grid.add_row(naked_bar)
    
    panel_charts = Panel(grid, title=f"[bold]Distribution Dashboard[/]", border_style="blue")
    console.print(panel_charts)

    # --- MAIN TABLE ---
    table = Table(box=box.SIMPLE_HEAD, expand=True, padding=(0, 1))
    
    table.add_column("#", justify="right", style="dim", width=3)
    table.add_column("ID", justify="center", width=2)
    table.add_column("Cat", style="magenta", width=8)
    table.add_column("Subcat", style="cyan", width=12)
    table.add_column("File", style="bold white", ratio=2)
    table.add_column("Size", justify="right", style="green", width=10)
    
    for i, f in enumerate(top_x):
        hex_col = RAINBOW_HEX[i % len(RAINBOW_HEX)]
        id_blk = f"[{hex_col}]█[/]"
        
        table.add_row(
            str(i + 1),
            id_blk,
            f.category,
            f.subcategory,
            f.rel_path,
            get_size_str(f.size)
        )
        
    console.print(table)
    if len(files) > limit:
        console.print(f"[dim]+ {len(files) - limit} other files hidden...[/]")

def interactive_manager(files, args):
    limit = args.limit
    while True:
        console.clear()
        console.rule("[bold blue]Polymath V9.1: Visual Interactive Mode[/]")
        
        if not files:
            console.print("[red]No files remaining![/]")
            return files

        draw_dashboard(files, limit)
        
        console.print(Panel(
            "[bold cyan]#[/]: Delete Item  |  "
            "[bold cyan]L <num>[/]: Set Limit  |  "
            "[bold green]W[/]: Write Bundle  |  "
            "[bold red]Q[/]: Quit",
            border_style="dim", expand=False
        ))
        
        choice = input(" > ").strip().lower()
        
        if choice == 'w': return files
        if choice == 'q': sys.exit(0)
        
        if choice.startswith('l '):
            try:
                new_limit = int(choice.split(' ')[1])
                if new_limit > 0: limit = new_limit
            except: pass
            continue
            
        try:
            # Handle multiple deletions like "1,2,5-7"
            indices = set()
            parts = choice.split(',')
            for part in parts:
                if '-' in part:
                    s, e = map(int, part.split('-'))
                    for x in range(s, e+1): indices.add(x-1)
                else:
                    indices.add(int(part)-1)
            
            # Sort current view to map indices correctly
            sorted_files = sorted(files, key=lambda x: x.size, reverse=True)
            
            # Identify files to remove
            to_remove = []
            for idx in indices:
                if 0 <= idx < len(sorted_files) and idx < limit: # Only allow deleting from visible list
                    to_remove.append(sorted_files[idx])
            
            if to_remove:
                console.print(f"[red]Deleting {len(to_remove)} files from bundle...[/]")
                for f in to_remove:
                    if f in files: files.remove(f)
                time.sleep(0.5)
                
        except: pass

def unbundle(md_file):
    if not os.path.exists(md_file):
        console.print(f"[red]File not found: {md_file}[/]")
        sys.exit(1)
    console.print(f"[cyan]Unbundling {md_file}...[/]")
    with open(md_file, 'r', encoding='utf-8', errors='replace') as f:
        lines = f.readlines()

    fp_reg = re.compile(r'^### .*File: `(.+)`')
    cb_start = re.compile(r'^```.*$')
    cb_end = re.compile(r'^```$')
    buf, path, cap, c, i = [], None, False, 0, 0
    
    with Progress(TextColumn("{task.description}"), BarColumn(), TextColumn("{task.completed} files")) as p:
        t = p.add_task("Restoring...", total=None)
        while i < len(lines):
            line = lines[i]
            m = fp_reg.match(line)
            if m:
                path = m.group(1)
                buf, cap = [], False
                # Look for code block start
                for j in range(i+1, i+20):
                    if j < len(lines) and cb_start.match(lines[j]):
                        i = j; cap = True; break
            elif cap:
                if cb_end.match(line.strip()):
                    full = os.path.join('.', path)
                    os.makedirs(os.path.dirname(full), exist_ok=True)
                    with open(full, 'w', encoding='utf-8') as out: out.write("".join(buf))
                    c += 1
                    p.update(t, advance=1)
                    cap, path = False, None
                else: buf.append(line)
            i += 1
    console.print(f"[bold green]Restored {c} files successfully.[/]")

# ==============================================================================
# MAIN
# ==============================================================================

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Advanced Codebase Bundler")
    parser.add_argument('root', nargs='?', default='.')
    parser.add_argument('--output', '-o', default=DEFAULT_OUTPUT_NAME)
    parser.add_argument('--unbundle', '-u', action='store_true')
    parser.add_argument('--interactive', '-i', action='store_true')
    parser.add_argument('--limit', '-l', type=int, default=DEFAULT_LIMIT)
    parser.add_argument('--max-size', type=int, default=DEFAULT_MAX_SIZE)
    args = parser.parse_args()

    if args.unbundle:
        unbundle(args.root if args.root!='.' else args.output)
        sys.exit(0)

    console.rule("[bold blue]Polymath Bundler V9.0: Deep Analysis[/]")
    
    files, skipped, size = scan_codebase(args)
    
    if not files:
        console.print("[red]No files found to bundle![/]")
        sys.exit(1)
        
    if args.interactive:
        files = interactive_manager(files, args)
        size = sum(f.size for f in files)
        
    console.print(f"[cyan]Found {len(files)} files. Generating elaborate bundle...[/]")
    
    generate_markdown(files, args, skipped, size)
    
    # Final Summary to Console
    grid = Table.grid(padding=1)
    grid.add_column()
    grid.add_column()
    grid.add_row(f"[bold]Output:[/]", f"[green]{args.output}[/]")
    grid.add_row(f"[bold]Total Size:[/]", f"{get_size_str(size)}")
    grid.add_row(f"[bold]Files:[/]", f"{len(files)}")
    grid.add_row(f"[bold]Skipped:[/]", f"{skipped}")
    
    console.print(Panel(grid, title="Success", border_style="green"))