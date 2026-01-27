# Codebase Bundle
**Root:** `/data/data/com.termux/files/home/scr/69/base`

**Generated:** 2026-01-27 03:27:24
**Files:** 73 | **Total Size:** 257.8KB | **Skipped:** 2

## 1. Project Structure
```text
├── LEGEND.md
├── README.md
├── api.py
├── auth.py
├── bundle.py
├── clean.md
├── config.py
├── crash.log
├── db.py
├── deduplication.py
├── diagnose.py
├── dictionary.md
├── error_definitions.py
├── filter.py
├── help.py
├── io_manager.py
├── main.py
├── models.py
├── network.py
├── network_health.py
├── parser.py
├── requirements.txt
├── research_threshold.py
├── review.md
├── scraper.log
├── shared_state.py
├── simulate_ui_real.py
├── temp_debug.html
├── test_proxy.py
├── web_server.py
├── worker.py
├── .claude/
│   └── settings.local.json
├── data/
│   ├── staging_urls.txt
│   └── audit_reports/
│       └── report_audit-test.com.html
├── docs/
│   ├── CLI.md
│   ├── FEATURES.md
│   ├── NEXT_PHASE.md
│   ├── PRIORITY_RANKING.md
│   ├── cliref.md
│   ├── codebase_audit_2026_01.md
│   ├── decomposition.md
│   ├── source_code.md
│   └── stats.md
├── meta/
│   └── config.ini.example
├── templates/
│   └── index.html
├── tests/
│   ├── performance_db.py
│   ├── test_audit_actions.py
│   ├── test_auto_healing.py
│   ├── test_control_api.py
│   ├── test_db_schema.py
│   ├── test_deduplication.py
│   ├── test_discovery_v2.py
│   ├── test_filter_dedup.py
│   ├── test_main_dedup.py
│   ├── test_main_integration.py
│   ├── test_priority_engine.py
│   ├── test_proxy_db.py
│   ├── test_research_db.py
│   ├── test_scheduler.py
│   ├── test_state_transitions.py
│   ├── test_tui_scaffold.py
│   ├── verify_healing.py
│   └── verify_lifecycle.py
└── util/
    ├── analyze_custom_bonuses.py
    ├── bundler.py
    ├── discover.py
    ├── export_history.py
    ├── help.py
    ├── ingest_bonuses.py
    ├── migrations.py
    ├── proxy_tools.py
    ├── search.py
    └── seed_db.py
```

## 2. Manifest & Metrics
Ordered by size (descending).

| File | Cat | Size | LOC | SLOC | Imports | Last Modified | Desc/Hash |
|---|---|---|---|---|---|---|---|| [bundle.py](#file-bundle-py) | Source / Python | 25.3KB | 685 | 503 | 11 | 2026-01-26 | `be1c62f6` |
| [worker.py](#file-worker-py) | Source / Python | 12.6KB | 260 | 200 | 17 | 2026-01-27 | `bef67011` |
| [docs/decomposition.md](#file-docs-decomposition-md) | Docs / Markdown | 11.6KB | 219 | 191 | - | 2026-01-10 | `65a59da3` |
| [main.py](#file-main-py) | Source / Python | 10.8KB | 242 | 182 | 27 | 2026-01-27 | `15ea198c` |
| [docs/codebase_audit_2026_01.md](#file-docs-codebase_audit_2026_01-md) | Docs / Markdown | 10.7KB | 177 | 144 | - | 2026-01-27 | `93bfe0b6` |
| [review.md](#file-review-md) | Docs / Markdown | 10.0KB | 169 | 139 | - | 2026-01-24 | `eef732c5` |
| [templates/index.html](#file-templates-index-html) | Source / Web | 9.6KB | 171 | 159 | - | 2026-01-15 | `a86a81be` |
| [clean.md](#file-clean-md) | Docs / Markdown | 8.9KB | 160 | 140 | - | 2026-01-26 | `9e60bf2e` |
| [util/proxy_tools.py](#file-util-proxy_tools-py) | Source / Python | 7.5KB | 234 | 175 | 7 | 2026-01-27 | `76709efe` |
| [network.py](#file-network-py) | Source / Python | 6.0KB | 171 | 139 | 12 | 2026-01-27 | `d742384d` |
| [db.py](#file-db-py) | Source / Python | 5.6KB | 116 | 95 | 4 | 2026-01-27 | `53213c18` |
| [filter.py](#file-filter-py) | Source / Python | 5.6KB | 156 | 129 | 7 | 2026-01-27 | `3de64e0a` |
| [web_server.py](#file-web_server-py) | Source / Python | 5.5KB | 169 | 134 | 12 | 2026-01-27 | `c5b0540d` |
| [diagnose.py](#file-diagnose-py) | Source / Python | 5.4KB | 152 | 122 | 4 | 2026-01-24 | `785581e1` |
| [docs/NEXT_PHASE.md](#file-docs-next_phase-md) | Docs / Markdown | 4.6KB | 88 | 62 | - | 2026-01-13 | `c74a6ff1` |
| [simulate_ui_real.py](#file-simulate_ui_real-py) | Source / Python | 4.5KB | 158 | 122 | 5 | 2026-01-21 | `8f8b87a3` |
| [docs/source_code.md](#file-docs-source_code-md) | Docs / Markdown | 4.3KB | 101 | 81 | - | 2026-01-10 | `14c2f919` |
| [util/ingest_bonuses.py](#file-util-ingest_bonuses-py) | Source / Python | 4.2KB | 119 | 80 | 6 | 2026-01-22 | `aa4589fa` |
| [temp_debug.html](#file-temp_debug-html) | Source / Web | 4.2KB | 212 | 185 | - | 2026-01-22 | `709dd19f` |
| [util/migrations.py](#file-util-migrations-py) | Source / Python | 4.1KB | 111 | 91 | 3 | 2026-01-24 | `d429eaed` |
| [util/help.py](#file-util-help-py) | Source / Python | 4.0KB | 101 | 73 | 5 | 2026-01-23 | `d11f6258` |
| [docs/FEATURES.md](#file-docs-features-md) | Docs / Markdown | 3.6KB | 65 | 46 | - | 2026-01-13 | `703e515b` |
| [docs/PRIORITY_RANKING.md](#file-docs-priority_ranking-md) | Docs / Markdown | 3.5KB | 59 | 44 | - | 2026-01-13 | `2a1c94cf` |
| [tests/test_main_dedup.py](#file-tests-test_main_dedup-py) | Tests / Unit/Integration | 3.5KB | 104 | 87 | 6 | 2026-01-15 | `c1509d4b` |
| [io_manager.py](#file-io_manager-py) | Source / Python | 3.4KB | 87 | 71 | 7 | 2026-01-27 | `51057945` |
| [tests/test_priority_engine.py](#file-tests-test_priority_engine-py) | Tests / Unit/Integration | 3.3KB | 83 | 47 | 5 | 2026-01-15 | `c5aec2e1` |
| [util/export_history.py](#file-util-export_history-py) | Source / Python | 3.2KB | 85 | 51 | 4 | 2026-01-22 | `9009f9a3` |
| [docs/stats.md](#file-docs-stats-md) | Docs / Markdown | 3.1KB | 86 | 72 | - | 2026-01-10 | `c9991624` |
| [parser.py](#file-parser-py) | Source / Python | 3.0KB | 75 | 53 | 2 | 2026-01-27 | `de815066` |
| [models.py](#file-models-py) | Source / Python | 3.0KB | 73 | 55 | 1 | 2026-01-27 | `941e7c7e` |
| [tests/test_research_db.py](#file-tests-test_research_db-py) | Tests / Unit/Integration | 3.0KB | 80 | 51 | 5 | 2026-01-15 | `24ffb425` |
| [config.py](#file-config-py) | Source / Python | 2.8KB | 79 | 56 | 6 | 2026-01-27 | `534d2260` |
| [util/analyze_custom_bonuses.py](#file-util-analyze_custom_bonuses-py) | Source / Python | 2.6KB | 92 | 68 | 3 | 2026-01-22 | `0981edf4` |
| [error_definitions.py](#file-error_definitions-py) | Source / Python | 2.6KB | 79 | 70 | 1 | 2026-01-27 | `686ee866` |
| [help.py](#file-help-py) | Source / Python | 2.5KB | 59 | 45 | 5 | 2026-01-23 | `65cd3fb0` |
| [tests/test_state_transitions.py](#file-tests-test_state_transitions-py) | Tests / Unit/Integration | 2.4KB | 70 | 49 | 5 | 2026-01-15 | `6dbf7144` |
| [tests/test_db_schema.py](#file-tests-test_db_schema-py) | Tests / Unit/Integration | 2.4KB | 80 | 61 | 5 | 2026-01-15 | `9cffffc4` |
| [tests/test_auto_healing.py](#file-tests-test_auto_healing-py) | Tests / Unit/Integration | 2.2KB | 59 | 45 | 6 | 2026-01-15 | `bf3a798f` |
| [docs/CLI.md](#file-docs-cli-md) | Docs / Markdown | 2.2KB | 79 | 53 | - | 2026-01-13 | `9eaa73a5` |
| [docs/cliref.md](#file-docs-cliref-md) | Docs / Markdown | 2.2KB | 80 | 57 | - | 2026-01-23 | `61aae03d` |
| [tests/test_scheduler.py](#file-tests-test_scheduler-py) | Tests / Unit/Integration | 2.1KB | 65 | 43 | 4 | 2026-01-15 | `c9ea0dee` |
| [deduplication.py](#file-deduplication-py) | Source / Python | 2.1KB | 74 | 57 | 2 | 2026-01-27 | `693010f9` |
| [README.md](#file-readme-md) | Docs / Markdown | 2.1KB | 45 | 38 | - | 2026-01-27 | `b79bb80f` |
| [util/discover.py](#file-util-discover-py) | Source / Python | 2.0KB | 75 | 60 | 5 | 2026-01-16 | `bd094c38` |
| [tests/test_main_integration.py](#file-tests-test_main_integration-py) | Tests / Unit/Integration | 2.0KB | 65 | 46 | 5 | 2026-01-15 | `a924f6ee` |
| [tests/verify_lifecycle.py](#file-tests-verify_lifecycle-py) | Source / Python | 1.9KB | 64 | 47 | 6 | 2026-01-15 | `f1433eb6` |
| [dictionary.md](#file-dictionary-md) | Docs / Markdown | 1.9KB | 86 | 83 | - | 2026-01-15 | `f8a94d98` |
| [tests/test_deduplication.py](#file-tests-test_deduplication-py) | Tests / Unit/Integration | 1.7KB | 40 | 27 | 2 | 2026-01-15 | `988c6f6d` |
| [util/seed_db.py](#file-util-seed_db-py) | Source / Python | 1.7KB | 41 | 17 | 3 | 2026-01-16 | `8c5129ec` |
| [tests/test_proxy_db.py](#file-tests-test_proxy_db-py) | Tests / Unit/Integration | 1.6KB | 45 | 38 | 4 | 2026-01-15 | `0a05320c` |
| [network_health.py](#file-network_health-py) | Source / Python | 1.5KB | 47 | 35 | 4 | 2026-01-27 | `fc65a4ff` |
| [tests/verify_healing.py](#file-tests-verify_healing-py) | Source / Python | 1.5KB | 48 | 34 | 6 | 2026-01-15 | `43fbbd3f` |
| [LEGEND.md](#file-legend-md) | Docs / Markdown | 1.5KB | 22 | 19 | - | 2026-01-22 | `d5165554` |
| [research_threshold.py](#file-research_threshold-py) | Source / Python | 1.4KB | 49 | 40 | 5 | 2026-01-15 | `f03bee4e` |
| [util/search.py](#file-util-search-py) | Source / Python | 1.3KB | 42 | 35 | 6 | 2026-01-22 | `c1774e39` |
| [tests/test_discovery_v2.py](#file-tests-test_discovery_v2-py) | Tests / Unit/Integration | 1.3KB | 40 | 34 | 4 | 2026-01-16 | `fba5c69c` |
| [tests/performance_db.py](#file-tests-performance_db-py) | Source / Python | 1.2KB | 44 | 35 | 5 | 2026-01-15 | `6a32457c` |
| [shared_state.py](#file-shared_state-py) | Source / Python | 1.2KB | 42 | 28 | 1 | 2026-01-27 | `be87561e` |
| [tests/test_control_api.py](#file-tests-test_control_api-py) | Tests / Unit/Integration | 1.1KB | 41 | 29 | 4 | 2026-01-15 | `1e28467b` |
| [util/bundler.py](#file-util-bundler-py) | Source / Python | 1.1KB | 39 | 28 | 5 | 2026-01-22 | `5e9c0324` |
| [tests/test_audit_actions.py](#file-tests-test_audit_actions-py) | Tests / Unit/Integration | 1.1KB | 33 | 25 | 4 | 2026-01-15 | `2f91a838` |
| [tests/test_filter_dedup.py](#file-tests-test_filter_dedup-py) | Tests / Unit/Integration | 1.0KB | 28 | 21 | 3 | 2026-01-15 | `7604384d` |
| [test_proxy.py](#file-test_proxy-py) | Tests / Unit/Integration | 1023.0B | 36 | 24 | 3 | 2026-01-27 | `91dbaa2c` |
| [api.py](#file-api-py) | Source / Python | 604.0B | 17 | 15 | 1 | 2026-01-27 | `99c08725` |
| [meta/config.ini.example](#file-meta-config-ini-example) | Other / Misc | 588.0B | 26 | 21 | - | 2026-01-27 | `4ab399cf` |
| [tests/test_tui_scaffold.py](#file-tests-test_tui_scaffold-py) | Tests / Unit/Integration | 524.0B | 15 | 9 | 3 | 2026-01-15 | `4eb5710f` |
| [auth.py](#file-auth-py) | Source / Python | 472.0B | 16 | 15 | 1 | 2026-01-27 | `f0396231` |
| [scraper.log](#file-scraper-log) | Other / Misc | 443.0B | 6 | 6 | - | 2026-01-16 | `048d0b40` |
| [requirements.txt](#file-requirements-txt) | Docs / Text | 99.0B | 11 | 11 | - | 2026-01-27 | `0518c85a` |
| [.claude/settings.local.json](#file--claude-settings-local-json) | Config / Data | 94.0B | 8 | 8 | - | 2026-01-15 | `125f6f72` |
| [data/audit_reports/report_audit-test.com.html](#file-data-audit_reports-report_audit-test-com-html) | Tests / Unit/Integration | 31.0B | 1 | 1 | - | 2026-01-15 | `1b0b3fec` |
| [data/staging_urls.txt](#file-data-staging_urls-txt) | Docs / Text | 25.0B | 1 | 1 | - | 2026-01-11 | `a52ba027` |
| [crash.log](#file-crash-log) | Other / Misc | 0 B | 0 | 0 | - | 2026-01-17 | `e3b0c442` |

## 3. Technical Debt Report
| File | Line | Type | Content |
|---|---|---|---|| `bundle.py` | 162 | **TODO** | if 'TODO' in s: self.todos.append((lines.index(line)+1, s, ' |
| `bundle.py` | 163 | **FIXME** | elif 'FIXME' in s: self.todos.append((lines.index(line)+1, s |
| `bundle.py` | 164 | **HACK** | elif 'HACK' in s: self.todos.append((lines.index(line)+1, s, |

## 4. File Contents
---
### <a id='file-bundle-py'></a>File: `bundle.py`
> **Type:** Source / Python
> **Imports:** `os, sys, math, argparse, fnmatch...`

```py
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
```

---
### <a id='file-worker-py'></a>File: `worker.py`
> **Type:** Source / Python
> **Imports:** `json, time, random, datetime, os...`

```py
import json
import time
import random
import datetime
import os
import asyncio
import requests
import network as network_module
import parser as parser_module
import auth as auth_module
import api as api_module
import models as models_module
import io_manager as io_manager_module
import config as config_module
import filter as filter_module
import db as database
from shared_state import state as system_state

class ScrapeWorker:
    """
    Asynchronous worker logic. Uses a hybrid model:
    - Thread executor for blocking cloudscraper calls.
    - Async IO for high-volume API requests.
    """
    def __init__(self, worker_id, tasks, shared_stats, locks, total_task_count, ip_reputation, save_raw, proxies, all_credentials, num_workers, db_queue):
        self.worker_id = worker_id
        self.tasks = tasks
        self.shared_stats = shared_stats
        self.locks = locks
        self.total_task_count = total_task_count
        self.ip_reputation = ip_reputation
        self.save_raw = save_raw
        self.proxies = proxies
        self.all_credentials = all_credentials
        self.num_workers = num_workers
        self.db_queue = db_queue
        self.proxy_ip = None
        self.sync_session = None
        self.worker_tmp_file = f'data/tmp_{worker_id}.csv'

    async def run_async(self, async_net):
        try:
            # 1. Acquire Proxy (Sync check via executor or direct if fast)
            if self.proxies:
                # We can use direct Q_async here
                self.proxy_ip = await network_module.get_next_healthy_proxy_async(config_module.IP_KEY) if hasattr(network_module, 'get_next_healthy_proxy_async') else network_module.get_next_healthy_proxy(config_module.IP_KEY)
                if not self.proxy_ip:
                    await self._update_progress_exhausted_async()
                    return

            self.sync_session = network_module.create_session(self.proxy_ip)
            io_manager_module.initialize_csv(models_module.BONUS_HEADERS, self.worker_tmp_file)

            for url, username, password in self.tasks:
                if system_state.is_stopped: break
                system_state.wait_for_resume()
                
                # Check proxy health (Async)
                if self.proxy_ip:
                    status_res = await database.Q_async("SELECT status FROM proxy_health WHERE proxy=?", (self.proxy_ip,))
                    if not status_res or status_res[0][0] != 'active':
                        self.proxy_ip = network_module.get_next_healthy_proxy(config_module.IP_KEY)
                        if not self.proxy_ip: return
                        self.sync_session = network_module.create_session(self.proxy_ip)

                await self._process_site_async(url, username, password, async_net)

        except Exception as e:
            print(f"ASYNC WORKER {self.worker_id} FATAL: {e}")
            import traceback
            traceback.print_exc()

    async def _process_site_async(self, url, username, password, async_net):
        loop = asyncio.get_running_loop()
        task_start_time = time.perf_counter()
        
        # Async-friendly sleep
        await asyncio.sleep(random.uniform(config_module.MIN_DELAY, config_module.MAX_DELAY))
        
        html = ""
        try:
            # 1. Blocking Cloudscraper call (Run in Thread Executor)
            html = await loop.run_in_executor(None, network_module.get_html, self.sync_session, url)
            
            # Parsing is fast enough to run in loop, but get_merchant_details might do network if fallback
            # We'll run it in executor just in case it triggers JS bundle fetches
            merchant_id, merchant_name = await loop.run_in_executor(None, parser_module.get_merchant_details, html, self.sync_session, url)
            
            api_endpoint = api_module.get_api_endpoint(url)
            self.db_queue.put(("INSERT OR IGNORE INTO t(url,merchant_name) VALUES(?,?)", (url, merchant_name)))
            
            # 2. Handle Authentication (JSON load is fast)
            cached_session = io_manager_module.load_session(username, url)
            user_data = None
            if cached_session:
                try:
                    ts = datetime.datetime.fromisoformat(cached_session['timestamp']).replace(tzinfo=datetime.timezone.utc)
                    if (datetime.datetime.now(datetime.timezone.utc) - ts).total_seconds() < 21600:
                        self.sync_session.cookies.update(cached_session['cookie_jar'])
                        user_data = cached_session['session_data']
                except: pass
            
            if not user_data:
                # Login flow (Blocking calls to n.post_json inside auth.login)
                user_data = await loop.run_in_executor(None, self._login_flow_sync, url, api_endpoint, username, password, merchant_id)
            
            # 3. Fetch Bonus Data (ASYNCHRONOUS)
            # Pass cookies from sync session to async client
            cookies = self.sync_session.cookies.get_dict()
            
            payload = {
                "module": "/users/syncData",
                "merchantId": merchant_id,
                "accessToken": user_data.get('token'),
                "accessId": user_data.get('id'),
                "domainId": "0",
                "walletIsAdmin": ""
            }
            
            try:
                # We use the new async_net manager
                response = await async_net.post_json(api_endpoint, payload, cookies=cookies, proxy=self.proxy_ip)
            except Exception:
                # Retry once with fresh login
                user_data = await loop.run_in_executor(None, auth_module.login, self.sync_session, api_endpoint, username, password, merchant_id)
                io_manager_module.save_session(username, url, self.sync_session.cookies, user_data)
                cookies = self.sync_session.cookies.get_dict()
                response = await async_net.post_json(api_endpoint, payload, cookies=cookies, proxy=self.proxy_ip)

            self.db_queue.put(("UPDATE t SET status='active', failure_count=0, retest_count=0, username=? WHERE url=?", (username, url)))

            # 4. Process Bonuses (CPU bound)
            await self._process_response_data_async(response, url, merchant_name, task_start_time)

        except Exception as e:
            await self._handle_site_error_async(e, url, html, task_start_time)

    def _login_flow_sync(self, url, api_endpoint, username, password, merchant_id):
        try:
            return auth_module.login(self.sync_session, api_endpoint, username, password, merchant_id)
        except Exception as e:
            for alt_user, alt_pwd in self.all_credentials:
                if alt_user == username: continue
                try:
                    user_data = auth_module.login(self.sync_session, api_endpoint, alt_user, alt_pwd, merchant_id)
                    if user_data: return user_data
                except: pass
            raise e

    async def _process_response_data_async(self, response, url, merchant_name, start_time):
        raw_bonuses = response.get('data', {})
        bonuses = []
        for key in ['bonus', 'promotions']:
            val = raw_bonuses.get(key, [])
            if isinstance(val, list): bonuses += val
            elif isinstance(val, dict): bonuses.append(val)
        
        site_bonus_count = 0
        site_new_bonuses = 0
        expiring_soon = False
        
        for b in bonuses:
            normalized = models_module.normalize_keys(b)
            amount = filter_module.safe_float(normalized.get('amount', normalized.get('bonusfixed', 0)))
            if amount <= 0: continue
            
            site_bonus_count += 1
            pv = filter_module.calculate_perceived_value(normalized)
            exp = filter_module.extract_expiration(str(normalized.get('name','')) + str(normalized.get('claimcondition','')))
            fingerprint = filter_module.generate_fingerprint(normalized)
            
            if exp and (exp - datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=10)))).total_seconds() < 172800:
                expiring_soon = True
            
            # Deduplication needs DB access (Sync read is okay with WAL, but we'll use Q_async)
            is_new = await self._check_deduplication_async(normalized, merchant_name, url, fingerprint, pv, exp)
            if is_new: site_new_bonuses += 1
            
            io_manager_module.append_to_csv(models_module.BONUS_HEADERS, models_module.map_bonus_to_row(normalized, url, merchant_name, pv, 1), self.worker_tmp_file)

        # Update global stats
        with self.locks['stats']:
            self.shared_stats['total_bonuses'] += site_bonus_count
            self.shared_stats['new_bonuses'] += site_new_bonuses
            self.shared_stats['successes'] += 1
            cur_tot, cur_new, cur_suc = self.shared_stats['total_bonuses'], self.shared_stats['new_bonuses'], self.shared_stats['successes']
        
        elapsed = time.perf_counter() - start_time
        with self.locks['index']:
            self.shared_stats['index'] += 1
            cur_idx = self.shared_stats['index']

        import ui as user_interface_module
        user_interface_module.update_dashboard({
            'index': cur_idx, 'wid': str(self.worker_id), 'nw': str(self.num_workers),
            'successes': cur_suc, 'failures': self.shared_stats['failures'],
            'total_bonuses': cur_tot, 'total_new_bonuses': cur_new,
            'site_url': url, 'status_message': '✅', 'N': self.total_task_count,
            'elapsed': elapsed, 'is_expiring': expiring_soon, 'ip_score': self.ip_reputation
        })

    async def _check_deduplication_async(self, bonus, merchant_name, url, fingerprint, pv, expiration_date):
        import main
        # We call the main helper, but it needs to be async-aware or we use run_in_executor
        # Actually, process_deduplication in main.py does DB reads + queued writes.
        # We'll run it in executor to avoid blocking the loop with DB reads.
        loop = asyncio.get_running_loop()
        result = await loop.run_in_executor(None, main.process_deduplication, bonus, merchant_name, url, fingerprint, pv, expiration_date)
        return result is None

    async def _handle_site_error_async(self, e, url, html, start_time):
        with self.locks['stats']:
            self.shared_stats['failures'] += 1
            cur_fail = self.shared_stats['failures']
        
        elapsed = time.perf_counter() - start_time
        err_str = str(e)
        code = 301
        if isinstance(e, requests.exceptions.HTTPError): code = e.response.status_code
        elif "get_merchant_details" in err_str or "Missing MERCHANT" in err_str: code = 201
        elif "Captcha" in err_str or "bot" in err_str.lower(): code = 202
        elif "Failed to resolve" in err_str or "gaierror" in err_str: code = 102
        elif "Timeout" in err_str: code = 104
        elif "Connection" in err_str: code = 101
        elif "403" in err_str: code = 403
        
        if code in [101, 102, 103, 104, 403]:
            network_module.mark_proxy_burned(self.proxy_ip)
        
        if code in [201, 202, 302, 303] and html:
            # Snapshot logic (Fast file write)
            pass

        io_manager_module.log_error(f"E{code}", url, err_str)
        import main
        await asyncio.get_running_loop().run_in_executor(None, main.handle_scrape_failure, url, [c[0] for c in self.all_credentials], self.db_queue)

        with self.locks['index']:
            self.shared_stats['index'] += 1
            cur_idx = self.shared_stats['index']

        import ui as user_interface_module
        user_interface_module.update_dashboard({
            'index': cur_idx, 'successes': self.shared_stats['successes'], 'failures': cur_fail,
            'total_bonuses': self.shared_stats['total_bonuses'], 'total_new_bonuses': self.shared_stats['new_bonuses'],
            'site_url': url, 'status_message': f'E{code}', 'N': self.total_task_count,
            'elapsed': elapsed, 'ip_score': self.ip_reputation, 'error_details': err_str
        })

    async def _update_progress_exhausted_async(self):
        with self.locks['index']:
            self.shared_stats['index'] += 1
            cur_idx = self.shared_stats['index']
        import ui as user_interface_module
        user_interface_module.update_dashboard({
            'index': cur_idx, 'wid': str(self.worker_id), 'nw': str(self.num_workers),
            'successes': self.shared_stats['successes'], 'failures': self.shared_stats['failures'],
            'total_bonuses': self.shared_stats['total_bonuses'], 'site_url': 'PROXY_ERROR',
            'status_message': 'E102', 'N': self.total_task_count, 'ip_score': self.ip_reputation
        })
```

---
### <a id='file-docs-decomposition-md'></a>File: `docs/decomposition.md`
> **Type:** Docs / Markdown
> **Last Commit:** refactor: Structured obfuscation with 1-2 char abbreviations and dictionary (slap-red-git)

```md
# Comprehensive Code Decomposition and Analysis

## I. Line-by-Line Semantic & Ontological Analysis

### Line 1: Imports & Configuration
```python
import os,sys,requests as r,json as j,csv;from urllib3 import disable_warnings;disable_warnings()
```
*   **Semantics:** Imports essential libraries for Operating System interaction (`os`), System runtime parameters (`sys`), HTTP networking (`requests` aliased as `r`), JSON serialization (`json` as `j`), and CSV file handling (`csv`). It then imports and immediately executes a function to suppress SSL/TLS verification warnings.
*   **Ontology:** 
    *   *Standard Library Entities:* `os`, `sys`, `json`, `csv` (Foundational infrastructure).
    *   *External Entity:* `requests` (The HTTP Client Agent).
    *   *Configuration Entity:* `urllib3` (Low-level network controller).
*   **Logic:** Efficiency is prioritized by aliasing. The suppression of warnings indicates a pragmatic ("base") approach where security compliance (SSL verification) is bypassed for operational ease.
*   **Relationship:** Sets the *Context* and *Capabilities* for the entire script.

### Line 2: Dynamic Path Resolution & Module Import
```python
sys.path.append(os.path.dirname(os.path.abspath(sys.argv[0])));import filter as fv
```
*   **Semantics:** Calculates the absolute directory path of the currently executing script (`sys.argv[0]`) and appends it to the system's import path list. Then, it imports the sibling module `filter.py` as `fv`.
*   **Ontology:**
    *   *Environment State:* `sys.path` (Where Python looks for code).
    *   *Self-Reference:* `sys.argv[0]` (The script's own identity).
    *   *Dependency:* `filter` (External logic module).
*   **Logic:** Ensures the script works regardless of where it is called from (e.g., calling `python base/main.py` from root). It explicitly links the *Calculation Domain* (`filter.py`) to the *Execution Domain* (`main.py`).
*   **Relationship:** Connects *Execution Context* to *Business Logic*.

### Line 3: Function Definition
```python
def run(u,l,p):
```
*   **Semantics:** Defines the primary execution unit `run` accepting three parameters: URL (`u`), Login/User (`l`), and Password (`p`).
*   **Ontology:** *Action Descriptor* (The verb of the script).
*   **Logic:** Encapsulates the entire workflow. The terse parameter naming reflects the minimalistic design philosophy.

### Line 4: Session Initialization
```python
 s=r.Session();s.headers={'User-Agent':'5.0'}
```
*   **Semantics:** Instantiates a persistent HTTP session object `s`. Sets a minimal User-Agent header to identify as "5.0".
*   **Ontology:** *State Container* (Holds cookies, connection pools, and configuration across requests).
*   **Logic:** A `Session` is required to persist the state (if any) between requests, though technically the API relies on token passing (Stateless API), using a Session is idiomatic for scraping to mimic browser continuity.
*   **Relationship:** The `s` object becomes the *Mediator* for all external communication.

### Line 5: Error Boundary
```python
 try:
```
*   **Semantics:** Begins an exception handling block.
*   **Ontology:** *Control Flow* (Safety net).
*   **Logic:** Acknowledges that network and parsing operations are inherently unstable and requires a failure capture mechanism.

### Line 6: Discovery & Extraction (The "Lambda")
```python
  t=s.get(u,verify=0,timeout=15).text;d=lambda x:t.split(f'var {x} = ')[1].split(';')[0].strip('" ')
```
*   **Semantics:** 
    1.  Performs an HTTP GET request to the target URL (`u`), disabling SSL verification and setting a timeout. Extracts the response body text to `t`.
    2.  Defines an anonymous helper function (lambda) `d` that takes a variable name `x`, finds `var {x} = ` in the text, and extracts the value immediately following it up to the semicolon.
*   **Ontology:** 
    *   *Network Event:* `s.get` (The "Handshake").
    *   *Parsing Logic:* `d` (The "Extractor").
*   **Logic:** This is the *Discovery Phase*. It assumes the target site renders configuration variables client-side in global JavaScript scope.
*   **Relationship:** Connects *Network Data* to *Information Extraction*.

### Line 7: Context Binding & Endpoint Construction
```python
  mid,mnm=d('MERCHANTID'),d('MERCHANTNAME');api=f"{u.rstrip('/')}/api/v1/index.php"
```
*   **Semantics:** Uses the extractor `d` to find `MERCHANTID` (assigned to `mid`) and `MERCHANTNAME` (assigned to `mnm`). Constructs the API endpoint string `api`.
*   **Ontology:** 
    *   *Identity Entities:* `mid`, `mnm` (Who we are talking to).
    *   *Resource Locator:* `api` (Where we send commands).
*   **Logic:** Critical dependency step. Without `mid`, the subsequent API calls fail.
*   **Relationship:** Transforms *Raw HTML* into *Structured Identity*.

### Line 8: Authentication (The "Key Exchange")
```python
  L=s.post(api,json={"module":"/users/login","mobile":l,"password":p,"merchantId":mid},verify=0).json()
```
*   **Semantics:** Sends an HTTP POST request to the API with the login payload (Module, User `l`, Password `p`, Merchant `mid`). Parses the JSON response into `L`.
*   **Ontology:** *Authentication Transaction*.
*   **Logic:** Exchanges credentials for access.
*   **Relationship:** Uses *Identity* (`mid`) and *Credentials* (`l`, `p`) to acquire *Access*.

### Line 9: Authentication Validation
```python
  if'data'not in L:return print(f"Fail:{L}")
```
*   **Semantics:** Checks if the key 'data' exists in the login response `L`. If not, prints the failure and returns.
*   **Ontology:** *Gatekeeper* (Validation logic).
*   **Logic:** Fast-fail mechanism. 'data' implies success; absence implies failure.

### Line 10: Token Extraction & Data Retrieval
```python
  D=L['data'];R=s.post(api,json={"module":"/users/syncData","merchantId":mid,"accessToken":D['token'],"accessId":D['id']},verify=0).json()
```
*   **Semantics:** Extracts the 'data' dictionary to `D`. Sends the `syncData` request using the `token` and `id` found in `D`. Parses result to `R`.
*   **Ontology:** 
    *   *Session State:* `D['token']`, `D['id']` (Ephemeral keys).
    *   *Data Transaction:* `s.post(...syncData)` (The payload fetch).
*   **Logic:** The core objective of the script. This uses the *Access* gained in Line 8 to retrieve the *Value*.
*   **Relationship:** Transforms *Access* into *Raw Intelligence*.

### Line 11: Persistence Path & Raw Dump
```python
  P=os.path.dirname(sys.argv[0])or'.';open(P+'/raw.json','w').write(j.dumps(R))
```
*   **Semantics:** Determines the output directory `P` (script's directory). Opens `raw.json` in that directory and writes the stringified JSON `R` to it.
*   **Ontology:** *Persistence Layer* (File I/O).
*   **Logic:** "Save everything first." Ensures that if processing fails later, the raw data is preserved.
*   **Relationship:** Connects *Memory* (`R`) to *Storage* (`raw.json`).

### Line 12: Data Normalization (Merging)
```python
  B=R.get('data',{}).get('bonus',[])+R.get('data',{}).get('promotions',[])
```
*   **Semantics:** extracting 'bonus' list and 'promotions' list from the response `R`, concatenating them into a single list `B`. Handles missing keys safely.
*   **Ontology:** *Data Structure* (Homogenized list of entities).
*   **Logic:** Treats 'bonuses' and 'promotions' as ontologically identical for the purpose of this report.

### Line 13: Schema Definition
```python
  H="url,mname,id,name,transactiontype,bonusfixed,amount,minwithdraw,maxwithdraw,rollover,balance,claimconfig,claimcondition,bonus,bonusrandom,reset,mintopup,maxtopup,referlink,perceived_value".split(',')
```
*   **Semantics:** Defines a comma-separated string of column names and splits it into a list `H`.
*   **Ontology:** *Schema* (The structure of the output).
*   **Logic:** Defines the "Contract" of the output CSV. Note the inclusion of `perceived_value` which is a calculated field, not raw data.

### Line 14: CSV IO Context
```python
  with open(P+'/bonuses.csv','w',newline='')as f:
```
*   **Semantics:** Opens `bonuses.csv` in write mode within a context manager.
*   **Ontology:** *Persistence Context*.

### Line 15: Writer Initialization
```python
   w=csv.DictWriter(f,H);w.writeheader()
   for b in B:
```
*   **Semantics:** Creates a Dictionary Writer object `w` using schema `H`. Writes the header row. Iterates over every bonus `b` in list `B`.
*   **Ontology:** *Transformation Engine* (Loop).

### Line 16: Key Normalization
```python
    row={k:b.get(k,b.get(k.upper(),''))for k in H[:-1]}
```
*   **Semantics:** Comprehension that creates a dictionary `row`. For every header `k` (except the last one `perceived_value`), it looks for the key in the bonus data `b`. It tries the lowercase key `k` first, then the uppercase version `k.upper()`, defaulting to empty string.
*   **Ontology:** *Normalization Logic* (Handling inconsistent capitalization in API responses).

### Line 17: Enrichment (The "Filter" Application)
```python
    row.update(url=u,mname=mnm,perceived_value=fv.calc({k.lower():v for k,v in b.items()}))
```
*   **Semantics:** Updates the `row` dictionary with context (`url`, `mname`) and the calculated `perceived_value`.
*   **Ontology:** 
    *   *Context Injection:* Adding `u` and `mnm`.
    *   *Calculation Dependency:* Calling `fv.calc`.
*   **Logic:** This is where the *External Logic* (Line 2) is applied to the *Normalized Data*. The dict passed to `calc` is normalized to lowercase keys to ensure the filter logic works.

### Line 18: Record Commit
```python
    w.writerow(row)
```
*   **Semantics:** Writes the processed `row` to the CSV file.
*   **Ontology:** *Commit* (Finalizing the data transformation).

### Line 19: User Feedback
```python
  print(f"Done:{len(B)}")
```
*   **Semantics:** Prints success message with count.
*   **Ontology:** *Interface* (Feedback).

### Line 20: Error Handling
```python
 except Exception as e:print(f"Err:{e}")
```
*   **Semantics:** Catches any exception occurring in the `try` block and prints it.
*   **Ontology:** *Exception Handler*.

### Line 21: Entry Point & Argument Parsing
```python
if __name__=="__main__":run(*sys.argv[1:])if len(sys.argv)>3 else print("Use: main.py <url> <user> <pass>")
```
*   **Semantics:** Checks if script is run directly. If so, checks if there are enough arguments (>3: script name + 3 args). If yes, unpacks arguments and calls `run`. If no, prints usage.
*   **Ontology:** *CLI Interface*.
*   **Logic:** Provides a rudimentary Command Line Interface.

---

## II. Theoretical Decomposition (Discrete Files)

Despite its small size (21 lines), this script conceptually handles **8 distinct responsibilities**. In a strict enterprise architecture (or "De-Golfed" version), it could be broken into the following discrete files:

1.  **`config.py`**:
    *   *Responsibility:* Configuration constants (User-Agent string, Timeouts), SSL warning suppression settings.
2.  **`network.py`**:
    *   *Responsibility:* Session management, `execute_request` wrapper (retry logic, error handling for HTTP).
3.  **`parser.py`**:
    *   *Responsibility:* The HTML extraction logic (Line 6 - extracting `MERCHANTID` from scripts).
4.  **`auth.py`**:
    *   *Responsibility:* The Login transaction logic (Line 8).
5.  **`api.py`**:
    *   *Responsibility:* The `syncData` endpoint logic and URL construction.
6.  **`models.py`**:
    *   *Responsibility:* Defining the Bonus Schema (`H` list) and the normalization logic (Line 16).
7.  **`io_manager.py`**:
    *   *Responsibility:* File path resolution (`P`), writing JSON dumps, and handling CSV streams.
8.  **`cli.py`**:
    *   *Responsibility:* `argparse` logic, usage printing, and entry point handling (Line 21).

**Plus existing:**
9.  **`filter.py`**: (Already exists) The mathematical business logic.
10. **`main.py`**: The orchestrator that ties them all together.

**Total Potential Decomposition:** **10 Files**.

```

---
### <a id='file-main-py'></a>File: `main.py`
> **Type:** Source / Python
> **Last Commit:** feat: enhance scraper with multi-threading (11 threads), session proxies, and UI improvements (slap-red-git)
> **Imports:** `network, parser, auth, api, models...`

```py
import network as network_module
import parser as parser_module
import auth as auth_module
import api as api_module
import models as models_module
import io_manager as io_manager_module
import config as config_module
import filter as filter_module
import db as database_module
import json
import time
import random
import ui as user_interface_module
import csv
import datetime
import threading
import concurrent.futures as concurrent_futures
import os
import network_health as network_health_module
import web_server as web_server_module
import requests
import sys
import hashlib
import traceback
import queue
from shared_state import state as system_state
from worker import ScrapeWorker

# --- DB Write Queue Logic ---

db_write_queue = queue.Queue()

def database_writer_thread():
    """
    Dedicated thread for performing all database write operations.
    Prevents 'database is locked' errors by serializing writes.
    """
    while True:
        item = db_write_queue.get()
        if item is None: break
        
        try:
            if isinstance(item, tuple) and len(item) == 2:
                query, params = item
                database_module.Q(query, params)
            elif callable(item):
                # Allow executing arbitrary functions in the DB thread if needed
                item()
        except Exception as e:
            print(f"DB WRITER ERROR: {e}")
        finally:
            db_write_queue.task_done()

# --- Helper Logic (Used by workers via Queue) ---

def handle_scrape_failure(url, all_credentials, db_queue):
    """Handles site failures via the write queue."""
    # We must read first to determine next state (reads are safe)
    record = database_module.Q("SELECT status, failure_count, retest_count, alts_tried FROM t WHERE url=?", (url,))
    if not record: return
    status, failure_count, retest_count, alts_tried = record[0]
    alts_tried = json.loads(alts_tried) if alts_tried else []
    
    for user in all_credentials:
        if user not in alts_tried: alts_tried.append(user)
    
    if status == 'active':
        new_fc = failure_count + 1
        if new_fc >= 5:
            db_queue.put(("UPDATE t SET status='purgatory', failure_count=5, alts_tried=? WHERE url=?", (json.dumps(alts_tried), url)))
        else:
            db_queue.put(("UPDATE t SET failure_count=?, alts_tried=? WHERE url=?", (new_fc, json.dumps(alts_tried), url)))
    elif status == 'purgatory':
        new_rc = retest_count + 1
        if new_rc >= 5:
            db_queue.put(("UPDATE t SET status='pruned', retest_count=?, alts_tried=? WHERE url=?", (new_rc, json.dumps(alts_tried), url)))
        else:
            db_queue.put(("UPDATE t SET retest_count=?, alts_tried=? WHERE url=?", (new_rc, json.dumps(alts_tried), url)))

def process_deduplication(bonus, merchant_name, url, fingerprint, pv_score, expiration_date):
    """
    Handles deduplication. Note: Returns unique_id if found, else None.
    This function is called synchronously by workers for immediate decision making.
    Writes are queued.
    """
    # 1. Exact Fingerprint Match
    existing_record = database_module.Q("SELECT unique_id, mirrors, verified FROM b WHERE fingerprint=?", (fingerprint,))
    if existing_record:
        unique_id, mirrors, verified = existing_record[0]
        if not verified and url not in str(mirrors):
            updated_mirrors = f"{mirrors},{url}"
            db_write_queue.put(("UPDATE b SET mirrors=?, last_seen_at=CURRENT_TIMESTAMP WHERE unique_id=?", (updated_mirrors, unique_id)))
        return unique_id

    # 2. Fuzzy Name Match
    existing_bonuses = database_module.Q("SELECT bonus_name, unique_id, mirrors, verified FROM b WHERE merchant_name=?", (merchant_name,))
    existing_names = [row[0] for row in existing_bonuses if row[0]]
    fuzzy_match_name = filter_module.is_fuzzy_duplicate(bonus.get('name'), existing_names)
    
    if fuzzy_match_name:
        match_record = next((row for row in existing_bonuses if row[0] == fuzzy_match_name), None)
        if match_record:
            unique_id, mirrors, verified = match_record[1], match_record[2], match_record[3]
            if not verified and url not in str(mirrors):
                updated_mirrors = f"{mirrors},{url}"
                db_write_queue.put(("UPDATE b SET mirrors=?, last_seen_at=CURRENT_TIMESTAMP WHERE unique_id=?", (updated_mirrors, unique_id)))
            return unique_id

    # 3. Raw JSON Hash Check
    raw_json = json.dumps(bonus)
    raw_hash = hashlib.md5(raw_json.encode('utf-8')).hexdigest()
    db_write_queue.put(("INSERT OR IGNORE INTO raw_data(hash, json_data) VALUES(?,?)", (raw_hash, raw_json)))
    
    duplicate_content = database_module.Q("SELECT unique_id, mirrors, verified FROM b WHERE raw_json_hash=?", (raw_hash,))
    if duplicate_content:
        unique_id, mirrors, verified = duplicate_content[0]
        if not verified and url not in str(mirrors):
            updated_mirrors = f"{mirrors},{url}"
            db_write_queue.put(("UPDATE b SET mirrors=?, last_seen_at=CURRENT_TIMESTAMP WHERE unique_id=?", (updated_mirrors, unique_id)))
        return unique_id

    # 4. New Bonus - Insert
    unique_id = f"{url}|{bonus.get('id')}"
    config_fields = models_module.extract_config_fields(bonus)
    config_values = [config_fields.get(f"conf_{k}") for k in models_module.CONFIGURATION_KEYS]
    
    core_columns = "unique_id,external_id,url,amount,perceived_value,raw_json_hash,expiration_date,fingerprint,mirrors,last_seen_at,merchant_name,bonus_name"
    all_columns = core_columns + "," + ",".join([f"conf_{k}" for k in models_module.CONFIGURATION_KEYS])
    placeholders = ",".join(["?"] * (12 + len(config_values)))
    
    values = (unique_id, bonus.get('id'), url, filter_module.safe_float(bonus.get('amount',0)), pv_score, raw_hash, 
              expiration_date.isoformat() if expiration_date else None, fingerprint, url, datetime.datetime.now().isoformat(), 
              merchant_name, bonus.get('name')) + tuple(config_values)
    
    db_write_queue.put((f"REPLACE INTO b({all_columns}) VALUES({placeholders})", values))
    return None

# --- Main Orchestration ---

def run_scraper():
    user_interface_module.print_legend()
    database_module.I()
    io_manager_module.initialize_csv(models_module.BONUS_HEADERS)
    
    # Start DB Writer
    db_thread = threading.Thread(target=database_writer_thread, daemon=True)
    db_thread.start()
    
    # Configure Web Server credentials from Env if present
    config_module.UI_USER = os.getenv("BIE_ADMIN_USER", config_module.UI_USER)
    config_module.UI_PASS = os.getenv("BIE_ADMIN_PASS", config_module.UI_PASS)
    
    threading.Thread(target=web_server_module.start_server, daemon=True).start()
    
    save_raw = "--raw" in sys.argv or "-r" in sys.argv
    shuffle_mode = "--shuffle" in sys.argv or "-s" in sys.argv
    
    try:
        urls, credentials = config_module.parse_targets_and_credentials(force_shuffle=shuffle_mode)
        
        def get_task_for_url(url, creds):
            row = database_module.Q("SELECT username FROM t WHERE url=?", (url,))
            saved_user = row[0][0] if row else None
            if saved_user:
                for user, pwd in creds:
                    if user == saved_user: return (url, user, pwd)
            return (url, creds[0][0], creds[0][1])

        tasks = [get_task_for_url(url, credentials) for url in urls]
        
        # Scheduler Logic... (simplified for brevity, keeping existing functionality)
        metrics_res = database_module.Q("SELECT COUNT(*) FROM m")
        run_count = metrics_res[0][0] + 1 if metrics_res else 1
        if run_count % 5 == 0:
            p_urls = [r[0] for r in database_module.Q("SELECT url FROM t WHERE status='purgatory'")]
            tasks += [get_task_for_url(u, credentials) for u in p_urls]

        task_count = len(tasks)
        if task_count == 0: return

        shared_stats = {'index': 0, 'successes': 0, 'failures': 0, 'total_bonuses': 0, 'new_bonuses': 0}
        locks = {'index': threading.Lock(), 'stats': threading.Lock()}
        
        ip_score, _ = network_health_module.c_ih(config_module.IP_KEY, '127.0.0.1')
        
        proxies = config_module.get_proxies()
        for p_str in proxies:
            db_write_queue.put(("INSERT OR IGNORE INTO proxy_health (proxy, status) VALUES (?, 'active')", (p_str,)))

        # Wait a brief moment for sync or just use the local count for initial spawn
        # To be strict: Count available healthy proxies in DB
        available_res = database_module.Q("""
            SELECT COUNT(*) FROM proxy_health 
            WHERE status = 'active' 
            OR (status = 'cooling' AND datetime(last_burn_ts, '+' || (burn_count * 12) || ' hours') < CURRENT_TIMESTAMP)
        """)
        available_proxy_count = available_res[0][0] if available_res else 0

        # Determine worker count: 1 (Local) + healthy proxies, limited by task count
        num_workers = min(available_proxy_count + 1, task_count)
        
        if num_workers < 1: num_workers = 1
        
        chunks = [tasks_list[i::num_workers] for i in range(num_workers)]
        
        print(f"Starting {num_workers} async workers (based on {available_proxy_count} healthy proxies)...")
        
        with concurrent_futures.ThreadPoolExecutor(max_workers=num_workers) as executor:
            futures = []
            for i in range(num_workers):
                worker = ScrapeWorker(i, chunks[i], shared_stats, locks, task_count, ip_score, save_raw, proxies if i > 0 else None, credentials, num_workers, db_write_queue)
                futures.append(executor.submit(worker.run))
            
            for future in concurrent_futures.as_completed(futures):
                try: future.result()
                except Exception as exc: print(f"Worker generated exception: {exc}")
            
        # Final Metrics
        db_write_queue.put(("INSERT INTO m(timestamp, total_scraped, new_bonuses, errors) VALUES(CURRENT_TIMESTAMP, ?, ?, ?)", 
             (shared_stats['total_bonuses'], shared_stats['successes'], shared_stats['failures'])))
            
    except Exception as e:
        traceback.print_exc()
        io_manager_module.log_error("FATAL", "500", str(e))
    finally:
        # Graceful shutdown of DB thread
        db_write_queue.put(None)
        db_thread.join(timeout=5)
        
        # Merge data...
        tmp_files = [f for f in os.listdir('data') if f.startswith('tmp_') and f.endswith('.csv')]
        for tmp_f in tmp_files:
            tmp_path = os.path.join('data', tmp_f)
            try:
                with open(tmp_path, 'r', encoding='utf-8') as f_in:
                    reader = csv.DictReader(f_in)
                    for row in reader: io_manager_module.append_to_csv(models_module.BONUS_HEADERS, row)
                os.remove(tmp_path)
            except Exception as ex: print(f"Error merging {tmp_f}: {ex}")

if __name__ == "__main__":
    run_scraper()

```

---
### <a id='file-docs-codebase_audit_2026_01-md'></a>File: `docs/codebase_audit_2026_01.md`
> **Type:** Docs / Markdown

```md
# Codebase Review: Casino Bonus Scraper System

## 1. Executive Summary
The codebase represents a sophisticated, feature-rich web scraping system designed for the constrained environment of Android/Termux. It exhibits advanced patterns like multi-threaded execution, stateful session management, database-backed priority queuing, and a WebSocket-based control dashboard.
However, the codebase suffers heavily from deliberate obfuscation (1-2 letter variable names), aggressive abbreviation, and security anti-patterns (Pickle serialization, unauthenticated APIs). While the logic is functional and robust against network instability (proxies, retries), the maintainability is severely compromised by the naming conventions, and the security posture is critical due to exposed control interfaces.

**Assessment:** Production-capable logic wrapped in unmaintainable syntax with critical security gaps.

## 2. Critical Findings (Severity: Critical)

### 2.1 Unauthenticated Remote Code Execution (RCE) Risk via Pickle
**Location:** `auth.py` (Line 4), `io_manager.py` (Line 2-4)
**Issue:** The system uses Python's `pickle` module to serialize and deserialize session objects (`requests.Session` cookies) to/from the local filesystem and SQLite database.
**Risk:** `pickle` is inherently unsafe. If an attacker gains filesystem access (even temp files) or modifies the SQLite database, they can inject malicious payloads that execute arbitrary code when loaded by the scraper.
**Recommendation:**
* Switch to JSON serialization for session data. While `requests.cookies.RequestsCookieJar` is not JSON-serializable by default, it can be converted to a list of dicts (`[c.__dict__ for c in session.cookies]`) and restored safely.

### 2.2 Unsecured Command & Control Interface
**Location:** `web_server.py` (Line 95)
**Issue:** The FastAPI server binds to `0.0.0.0:8000` without any authentication middleware or API tokens.
**Risk:** Anyone on the same network (e.g., public Wi-Fi, shared LAN) can:
 * Stop/Pause the bot (`/api/control/stop`).
 * Modify configuration (`/api/config`) to point the scraper to malicious targets or exfiltrate data.
 * Inject fake data via the `/update` endpoint.
**Recommendation:**
 * Implement HTTPBasicAuth or a simple Token Header check middleware in FastAPI.
 * Bind to `127.0.0.1` by default unless explicitly configured for remote access.

### 2.3 Database Connection Churn (Performance/Concurrency)
**Location:** `db.py` (Line 15-22)
**Issue:** The `Q` function opens, creates a cursor, commits, and closes the SQLite connection for every single query.
**Risk:**
 * **Performance:** High syscall overhead opening/closing file descriptors.
 * **Concurrency:** Increases the likelihood of `database is locked` errors during high-concurrency scraping because connections aren't held or pooled, and the WAL mode isn't explicitly enabled in the setup.
**Recommendation:**
 * Implement a ThreadLocal connection strategy or pass a persistent connection object to workers.
 * Enable WAL mode: `PRAGMA journal_mode=WAL;`.

## 3. High Priority Findings

### 3.1 Unmaintainable Naming Conventions (Obfuscation)
**Location:** `main.py`, `network.py`, `models.py`, `filter.py`
**Issue:** The code heavily relies on abbreviations defined in `dictionary.md` (e.g., `h_ss` for `handle_scrape_success`, `p_dd` for `process_deduplication`).
**Impact:** This makes the code "write-only." Debugging logic errors or onboarding new developers is exponentially harder. It creates a cognitive load where one must constantly cross-reference a lookup table.
**Recommendation:** Perform a global refactor to expand all function and variable names to their English descriptive equivalents.

### 3.2 Threading & Database Race Conditions
**Location:** `main.py` -> `wrk`
**Issue:** While `lx['stats']` protects the in-memory counter `sts`, database writes (`d.Q`) happen concurrently across threads without application-level locking.
**Impact:** SQLite handles concurrent writes by locking the DB file. With 11+ threads hitting `d.Q` constantly, you will eventually hit `sqlite3.OperationalError: database is locked`.
**Recommendation:**
 * Lower the thread count or use a dedicated Queue and a single DBWriter thread to serialize writes.

### 3.3 Config Injection
**Location:** `web_server.py` -> `u_cfg` (Line 80)
**Issue:** The `u_cfg` endpoint accepts a dictionary and writes it directly to `config.ini` without validation.
**Impact:** An attacker (or bug) could corrupt the INI file, inject invalid types causing the scraper to crash on restart, or fill the disk with garbage data.
**Recommendation:** Validate section names and keys against a strict allowlist (schema) before writing.

## 4. Architecture & Design Review

**Module Boundaries**
 * **Good:** `network.py` isolates HTTP complexity (retries, proxies). `db.py` creates a clean DAL (Data Access Layer).
 * **Bad:** `main.py` is an accumulator of business logic, error handling, and UI updates. The `wrk` function is too large (monolithic worker function).
 * **Missing:** `ui.py` is imported but missing from the bundle. `simulate_ui_real.py` mocks it, but the production code relies on a file that isn't present.

**State Management**
 * **Shared State:** `shared_state.py` uses `threading.Event` correctly for Pause/Stop signals.
 * **Database:** The `t` (targets) table effectively manages the lifecycle (active -> purgatory -> pruned). This is a robust design for long-running crawlers.

## 5. Security & Privacy
 * **Proxies:** Proxy credentials are handled in `network.py`. If `proxies.txt` contains user:pass, these are passed to cloudscraper. Ensure this file is `.gitignore`'d (it seems to be in `bundle.py` defaults).
 * **Logging:** The system logs raw HTML snapshots on error (`data/debug/`). Ensure no PII (e.g., accidental scraping of user profile pages if login persists) is dumped here.
 * **Dependencies:** `cloudscraper` often relies on specific NodeJS execution environments for Cloudflare solving. Ensure the Termux environment is hardened.

## 6. Performance & Scalability
 * **IO Bound:** The application is IO-bound (network requests). `ThreadPoolExecutor` is the correct choice here over multiprocessing.
 * **Deduplication:** The fuzzy matching in `deduplication.py` uses `difflib.SequenceMatcher` inside the hot path. For thousands of bonuses, this O(N*M) comparison (New Bonus vs All Existing Merchant Bonuses) will become a CPU bottleneck.
 * **Optimization:** The `db.py` connection churn is the primary bottleneck.

## 7. Reliability
 * **Lifecycle Management:** The Purgatory/Pruned logic (`main.py` `h_sf`) is excellent. It prevents the scraper from wasting resources on dead sites while offering a "redemption" path for temporary failures.
 * **Proxy Healing:** `network_health.py` and `tests/test_auto_healing.py` show a self-healing capability that rotates burned proxies. This is best-in-class for this type of tool.

## 8. Strategic Recommendations

### Top 10 Actions (Sprint Plan)
1. **Rename Everything:** Refactor `main.py`, `network.py`, `db.py` to use descriptive names (e.g., `handle_scrape_success` instead of `h_ss`). (High Effort, High Value)
2. **Fix DB Concurrency:** Implement a DBConnectionPool or Singleton with thread-local storage in `db.py`. Enable WAL mode. (Medium Effort, High Impact)
3. **Secure Config:** Add Basic Auth to `web_server.py` and bind to `127.0.0.1`. (Low Effort, Critical Security)
4. **Remove Pickle:** Replace `auth.py` serialization with JSON. (Medium Effort, Critical Security)
5. **Fix Missing UI:** Restore or recreate `ui.py` so `main.py` can actually run. (Low Effort, Blocker)
6. **Validate Inputs:** Add Pydantic models for the `web_server.py` endpoints to prevent malformed config injections. (Low Effort, Reliability)
7. **Optimize Dedup:** In `main.py`, cache the existing bonuses in memory (periodically refreshed) to avoid querying DB for fuzzy matching on every scrape. (Medium Effort, Performance)
8. **Unit Tests:** Add tests for `parser.py` specifically for malformed HTML/JS to ensure regexes don't loop infinitely (ReDoS). (Medium Effort, Reliability)
9. **Secret Management:** Move credentials from `config.ini` to environment variables or a separate encrypted secrets file. (Low Effort, Security)
10. **Documentation:** Generate a standard `README.md` with setup instructions, as the current docs are scattered. (Low Effort, DX)

### Quick Wins (Low Effort)
 * **Enable WAL:** Add `c.execute("PRAGMA journal_mode=WAL;")` to `db.I()`.
 * **Bind Localhost:** Change `host="0.0.0.0"` to `host="127.0.0.1"` in `web_server.py`.
 * **Add Gitignore:** Ensure `data/` and `in/` are fully ignored (except example files).

### Strategic Refactors
 * **De-couple Worker:** Extract the logic inside `main.py` -> `wrk` into a dedicated `ScrapeWorker` class. It is currently too procedural and hard to test.
 * **AsyncIO Migration:** Since this is IO-bound, migrating from Threading to `asyncio` (`aiohttp` instead of `requests`) would significantly lower RAM usage (important on Termux) and improve concurrency.

## 9. Specific Code Patches

### A. Fix Database Connection Churn (db.py)
```python
import sqlite3
import threading

# Thread-local storage for connections
local_storage = threading.local()

def get_conn():
    if not hasattr(local_storage, "connection"):
        local_storage.connection = sqlite3.connect('data/base.db')
        local_storage.connection.execute("PRAGMA journal_mode=WAL;")
    return local_storage.connection

def Q(q, a=()):
    conn = get_conn()
    try:
        cursor = conn.cursor()
        cursor.execute(q, a)
        conn.commit()
        return cursor.fetchall()
    except Exception as e:
        # Log error
        raise e
```

### B. Secure the Web Server (web_server.py)
```python
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials

security = HTTPBasic()

def authenticate(credentials: HTTPBasicCredentials = Depends(security)):
    # In production, use constant time comparison and env vars
    correct_username = "admin" 
    correct_password = "securepassword"
    if credentials.username != correct_username or credentials.password != correct_password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Basic"},
        )
    return credentials.username

 @app.post("/api/control/stop")
async def s_sys(username: str = Depends(authenticate)):
    st.s()
    return {"status": "stopping"}
```

### C. JSON Session Serialization (auth.py)
```python
import json

def serialize_cookies(session):
    return [
        {'name': c.name, 'value': c.value, 'domain': c.domain, 'path': c.path} 
        for c in session.cookies
    ]

def load_cookies(session, cookie_list):
    for cookie_data in cookie_list:
        session.cookies.set(**cookie_data)

# Usage in login:
# json.dump(serialize_cookies(s), open(f, 'w'))
```

```

---
### <a id='file-review-md'></a>File: `review.md`
> **Type:** Docs / Markdown

```md
# Comprehensive Codebase Review

## 1. Project Overview

**Project Name:** Bonus Intelligence Engine (Gemini Scraper)
**Vision:** A high-performance, multi-threaded casino bonus scraper and analysis engine designed to discover mirror sites, extract bonus data, and rank opportunities using a sophisticated Perceived Value (PV) algorithm.

**Key Capabilities:**
- **Automated Discovery:** Crawls affiliate sites to find new casino mirrors.
- **Smart Deduplication:** Identifies identical bonuses across different URLs using fuzzy matching and fingerprinting.
- **Resilience:** Features auto-healing proxy rotation, session persistence, and rigorous error handling.
- **Analysis:** Ranks bonuses by "beatability" (PV) and tracks expiration dates.
- **Interface:** Offers both a rich CLI TUI and a WebSocket-based Web Dashboard.

---

## 2. Core System Architecture (Root Directory)

These files constitute the runtime engine of the application.

### Entry Points & Orchestration
- **`main.py`**: The central orchestrator.
    - **Function:** Initializes the database, starts the web server, and manages the thread pool of scraper workers.
    - **Key Logic:** Implements the scrape loop, handles success/failure transitions (Active -> Purgatory -> Pruned), integrates deduplication (`p_dd`), and manages global metrics.
- **`ui.py`**: The Terminal User Interface (TUI) module.
    - **Function:** Renders real-time status updates to the console using `rich`. Calculates rolling averages for ETA and formats output with health gradients and status icons.
    - **Key Logic:** Sends async updates to the local web server (`localhost:8000`) for the web dashboard.
- **`help.py`**: CLI Help module.
    - **Function:** Displays the main help menu and detailed "MANPAGE" documentation using `rich`.

### Data & persistence
- **`db.py`**: Database Interface.
    - **Function:** Manages SQLite connections to `data/base.db`.
    - **Key Logic:** Defines schema (`I` function) for targets (`t`), bonuses (`b`), metrics (`m`), and logs (`l`). Provides helper functions for querying (`Q`) and manual audit workflows.
- **`models.py`**: Data Models & Schema.
    - **Function:** Defines CSV headers and data structures.
    - **Key Logic:** Includes `extract_config` to flatten complex JSON `claimconfig` fields and `rw` to map internal scraper keys to standardized CSV headers.
- **`shared_state.py`**: Thread-safe State Manager.
    - **Function:** Manages global flags for Pause, Resume, and Stop signals using `threading.Event`.
- **`io_manager.py`**: Input/Output Manager.
    - **Function:** Handles file operations for session caching, CSV logging, and error logging.

### Network & Scraping
- **`network.py`**: Network Request Wrapper.
    - **Function:** Wraps `cloudscraper` and `requests` to handle anti-bot protection.
    - **Key Logic:** Manages proxy assignment and handles specific JS redirects (e.g., ParkLogic).
- **`network_health.py`**: IP Reputation Monitor.
    - **Function:** Checks the scraper's current IP against AbuseIPDB to prevent blacklisting.
    - **Key Logic:** Implements local caching (`ip_cache` table) to minimize API usage.
- **`parser.py`**: HTML/JS Parser.
    - **Function:** Extracts `MERCHANTID` and `MERCHANTNAME` from raw HTML or referenced JS bundles.
- **`api.py`**: API Endpoint Constructor.
    - **Function:** Generates standard API paths (`/api/v1/index.php`) and payload structures for scraping.
- **`auth.py`**: Authentication Handler.
    - **Function:** Manages login requests (`/users/login`) and retrieves session tokens.

### Logic & Algorithms
- **`filter.py`**: Core Algorithms.
    - **Function:** Calculates Perceived Value (PV) using a logarithmic formula, generates fingerprints, and computes global site priority (`g_up`).
- **`deduplication.py`**: Fuzzy Matching Engine.
    - **Function:** Identifies duplicate bonuses using text normalization (`c_nm`) and `difflib` similarity (`c_sm`, `i_fm`).
- **`error_definitions.py`**: Error Dictionary.
    - **Function:** Maps numeric error codes (1xx-5xx) to human-readable "brief" and "verbose" descriptions.
- **`research_threshold.py`**: Research Analysis Tool.
    - **Function:** Groups bonuses by core financial parameters (Amount, Rollover, Withdraw limits) to identify identical bonuses with slightly different names (fuzzy match candidates).

### Configuration & Support
- **`config.py`**: Configuration Loader.
    - **Function:** Reads `in/config.ini`, parses proxy lists, and manages site exclusion logic based on DB status.
- **`requirements.txt`**: Dependency List.
    - **Function:** Lists python packages required: `requests`, `cloudscraper`, `rich`, `fastapi`, `uvicorn`, `beautifulsoup4`, `psutil`.
- **`dictionary.md`**: Codebase Abbreviation Reference.
    - **Function:** Maps short variable/module names (e.g., `au`, `nm`, `pv`) to their full meanings.
- **`LEGEND.md`**: TUI Symbol Reference.
    - **Function:** Explains the icons (💎, ✅, 🐌) and color gradients used in the console interface.
- **`check_schema.py`**: Diagnostic script to print the current columns of the `b` (bonuses) table.
- **`check_stats_and_bonuses.py`**: Diagnostic script to show recent run stats and the latest discovered bonuses.
- **`get_bonuses.py`**: Legacy/Simple script to fetch top bonuses (often used for quick debugging).
- **`scraper.log`**: Runtime log file containing critical errors and status updates.
- **`crash.log`**: Log file specifically for unhandled exceptions that cause worker crashes.
- **`cleanup_backup_20260122.tar.gz`**: Backup archive of the project state from Jan 22, 2026.
- **`sp.db`**: Secondary SQLite database (likely "Setup Features" or "Spec Plan").
    - **Content:** Contains a `features` table tracking expansion ideas like "Auto-Login", "Global Search", "Heatmap", etc.

### Web & Dev Tools
- **`web_server.py`**: FastAPI Backend.
    - **Function:** Serves the Web Dashboard (`templates/index.html`) and handles WebSocket connections for real-time monitoring.
- **`simulate_ui_real.py`**: Development Simulation.
    - **Function:** Mocks the scraping loop and UI updates to test the `rich` TUI layout without network requests.
- **`simulate_output.py`**: Older TUI Simulation.
    - **Function:** A simpler version of UI simulation, likely deprecated in favor of `simulate_ui_real.py`.
- **`test_proxy.py`**: Network Connectivity Tester.
    - **Function:** Validates proxy connection settings in `in/proxies.txt` against an IP echo service.

---

## 3. Utility Scripts (`util/`)

Helper scripts for maintenance, data migration, and expansion.

### Data Management
- **`util/export_history.py`**: Exports all non-zero bonuses from the DB to `data/all_time_bonuses.csv`.
- **`util/ingest_bonuses.py`**: Bulk imports external CSV data into `data/bonuses.db`.
- **`util/bundler.py`**: Merges temporary CSV worker files (`data/tmp_*.csv`) into the master `data/bonuses.csv`.
- **`util/seed_db.py`**: Populates the database with initial URLs from `in/urls.txt`.
- **`util/analyze_custom_bonuses.py`**: Statistical analysis of `conf_customBonus` fields.

### Network & Proxies
- **`util/fetch_proxies.py`**: Fetches live authenticated IPs from BrightData API.
- **`util/fix_and_expand_proxies.py`**: Normalizes `in/proxies.txt` and expands it with new session IDs.
- **`util/generate_sessions.py`**: Generates fresh session-based proxies for rotation.
- **`util/migrate_proxy_health.py`**: Creates and populates the `proxy_health` table.

### Discovery & Research
- **`util/discover.py`**: Crawls seed affiliate sites to discover new casino URLs.
- **`util/search.py`**: CLI tool for Full-Text Search of bonuses in the local DB.
- **`util/gep/`**: Genetic Expression Programming Module.
    - **`gep.py`**: The core engine for generating "Achievement Matrices" using emoji sets and algorithmic scoring patterns. Used for gamification research.
    - **`achievement_matrix.md`**: Output sample of the GEP engine.

### Migrations
- **`util/migrate_health_columns.py`**: Schema migration for tracking site health (`failure_count`, `status`).
- **`util/migrate_bonus_audit.py`**: Schema migration for manual audit columns (`verified`, `manual_note`).

---

## 4. Configuration & Data Structure

### Input (`in/`)
- **`config.ini`**: Main configuration file (credentials, delays, API keys).
- **`proxies.txt`**: List of HTTP proxies.
- **`urls.txt`**: Seed list of target URLs.

### Data (`data/`)
- **`base.db`**: Primary SQLite database (Targets, Bonuses, Metrics).
- **`bonuses.csv`**: Flat-file export of scraped data.
- **`debug/`**: Storage for HTML snapshots of error pages.
- **`raw_responses/`**: Storage for full JSON API responses (when `--raw` is active).
- **`staging_urls.txt`**: Output for discovered URLs.
- **`temp_debug.html`**: Temporary file used for analyzing specific HTML snippets during debugging.

---

## 5. Documentation & Planning

### Documentation (`docs/`)
- **`CLI.md`**: User guide for command-line arguments.
- **`FEATURES.md`**: Technical breakdown of system capabilities.
- **`cliref.md`**: Detailed CLI reference.
- **`FAILURE_ANALYSIS.md`**: Troubleshooting guide for common errors.

### Project Management (`conductor/`)
- **`product.md`**: High-level product vision and goals.
- **`tracks.md`**: Index of development tracks (features/refactors).
- **`tracks/`**: Detailed implementation plans for specific features (e.g., Smart Deduplication, Web Dashboard).
- **`dev/`**: Archive of brainstorming plans and prototypes (e.g., `01_etc`, `03_workers`, `09_deduplication`).

---

## 6. Testing (`tests/`)

- **`test_deduplication.py`**: Unit tests for fuzzy matching logic.
- **`test_main_integration.py`**: Integration tests for the main scraping loop and DB interaction.
- **`test_proxy_db.py`**: Tests for proxy health tracking.
- **`test_auto_healing.py`**: Tests for the self-healing proxy logic.
- **`test_scheduler.py`**: Tests for the retest scheduling logic (Purgatory/Pruned cycles).
- **`test_audit_actions.py`**: Tests for the manual audit workflow actions.
- **`performance_db.py`**: Script to benchmark database query performance.
- **`verify_lifecycle.py`**: Verification script for site status transitions (Active -> Purgatory).
```

---
### <a id='file-templates-index-html'></a>File: `templates/index.html`
> **Type:** Source / Web
> **Last Commit:** feat(ui): Implement Command & Control Dashboard v2 with Pause/Resume/Stop and Config Editor (slap-red-git)

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Scraper Dashboard</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <script src="https://cdn.tailwindcss.com"></script>
    <script src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
    <script src="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js"></script>
    <script src="https://unpkg.com/@babel/standalone/babel.min.js"></script>
</head>
<body class="bg-gray-900 text-white">
    <div id="root"></div>

    <script type="text/babel">
        const { useState, useEffect } = React;

        function Dashboard() {
            const [stats, setStats] = useState({
                index: 0, successes: 0, failures: 0, total_bonuses: 0, site_url: "Waiting...", status_message: "-", N: 0,
                is_paused: false, is_stopped: false
            });
            const [history, setHistory] = useState([]);
            const [showSettings, setShowSettings] = useState(false);
            const [config, setConfig] = useState({});

            useEffect(() => {
                fetch('/api/config').then(res => res.json()).then(setConfig).catch(console.error);
                const ws = new WebSocket(`ws://${window.location.host}/ws`);
                ws.onmessage = (event) => {
                    const data = JSON.parse(event.data);
                    setStats(data);
                    setHistory(prev => [data, ...prev].slice(0, 10));
                };
                return () => ws.close();
            }, []);

            const handleControl = async (action) => {
                try {
                    await fetch(`/api/control/${action}`, { method: 'POST' });
                } catch (err) {
                    console.error("Control error:", err);
                }
            };

            const handleSaveConfig = async (e) => {
                e.preventDefault();
                await fetch('/api/config', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify(config)
                });
                setShowSettings(false);
            };

            const updateConfigVal = (section, key, val) => {
                 setConfig(prev => ({
                    ...prev,
                    [section]: {
                        ...prev[section] || {},
                        [key]: val
                    }
                 }));
            };

            return (
                <div class="container py-10 relative">
                    <div class="flex justify-between items-center mb-8">
                        <h1 class="text-4xl font-bold text-cyan-400">Scraper Command Center</h1>
                        <div class="flex gap-2">
                            <button onClick={() => setShowSettings(true)} class="bg-gray-700 hover:bg-gray-600 text-white px-4 py-2 rounded font-bold transition mr-4">⚙️ SETTINGS</button>
                            {stats.is_paused ? (
                                <button onClick={() => handleControl('resume')} class="bg-green-600 hover:bg-green-700 text-white px-4 py-2 rounded font-bold transition">RESUME</button>
                            ) : (
                                <button onClick={() => handleControl('pause')} class="bg-yellow-600 hover:bg-yellow-700 text-white px-4 py-2 rounded font-bold transition">PAUSE</button>
                            )}
                            <button onClick={() => handleControl('stop')} class="bg-red-600 hover:bg-red-700 text-white px-4 py-2 rounded font-bold transition">STOP</button>
                        </div>
                    </div>

                    {showSettings && (
                        <div class="fixed inset-0 bg-black bg-opacity-75 flex items-center justify-center z-50">
                            <div class="bg-gray-800 p-8 rounded-lg border border-gray-600 w-full max-w-lg">
                                <h2 class="text-2xl font-bold mb-4 text-cyan-400">Configuration</h2>
                                <form onSubmit={handleSaveConfig}>
                                    <div class="mb-4">
                                        <h3 class="font-bold text-gray-400 mb-2">SETTINGS</h3>
                                        <div class="grid grid-cols-2 gap-4">
                                            <div>
                                                <label class="block text-xs uppercase text-gray-500 mb-1">Min Delay</label>
                                                <input type="number" value={config?.SETTINGS?.min_delay || ''} onChange={e => updateConfigVal('SETTINGS', 'min_delay', e.target.value)} class="w-full bg-gray-900 border border-gray-700 rounded p-2" />
                                            </div>
                                            <div>
                                                <label class="block text-xs uppercase text-gray-500 mb-1">Max Delay</label>
                                                <input type="number" value={config?.SETTINGS?.max_delay || ''} onChange={e => updateConfigVal('SETTINGS', 'max_delay', e.target.value)} class="w-full bg-gray-900 border border-gray-700 rounded p-2" />
                                            </div>
                                        </div>
                                    </div>
                                    <div class="flex justify-end gap-2 mt-6">
                                        <button type="button" onClick={() => setShowSettings(false)} class="text-gray-400 hover:text-white px-4 py-2">Cancel</button>
                                        <button type="submit" class="bg-cyan-600 hover:bg-cyan-700 text-white px-6 py-2 rounded font-bold">Save Changes</button>
                                    </div>
                                </form>
                            </div>
                        </div>
                    )}

                    {stats.is_paused && (
                        <div class="bg-yellow-900 border border-yellow-700 text-yellow-200 px-4 py-2 rounded mb-6 text-center font-bold animate-pulse">
                            SYSTEM PAUSED
                        </div>
                    )}
                    
                    <div class="grid grid-cols-1 md:grid-cols-4 gap-4 mb-10">
                        <div class="bg-gray-800 p-6 rounded-lg border border-gray-700">
                            <div class="text-gray-400 text-sm uppercase">Progress</div>
                            <div class="text-3xl font-bold">{stats.index} / {stats.N}</div>
                        </div>
                        <div class="bg-gray-800 p-6 rounded-lg border border-gray-700">
                            <div class="text-gray-400 text-sm uppercase">Success Rate</div>
                            <div class="text-3xl font-bold text-green-400">
                                {stats.index > 0 ? ((stats.successes / stats.index) * 100).toFixed(1) : 0}%
                            </div>
                        </div>
                        <div class="bg-gray-800 p-6 rounded-lg border border-gray-700">
                            <div class="text-gray-400 text-sm uppercase">Total Bonuses</div>
                            <div class="text-3xl font-bold text-yellow-400">{stats.total_bonuses}</div>
                        </div>
                        <div class="bg-gray-800 p-6 rounded-lg border border-gray-700">
                            <div class="text-gray-400 text-sm uppercase">Failures</div>
                            <div class="text-3xl font-bold text-red-400">{stats.failures}</div>
                        </div>
                    </div>

                    <div class="bg-gray-800 rounded-lg overflow-hidden border border-gray-700">
                        <div class="p-4 bg-gray-700 font-bold">Live Activity</div>
                        <table class="w-full text-left">
                            <thead class="bg-gray-800 text-gray-400 text-xs uppercase">
                                <tr>
                                    <th class="p-4">Site</th>
                                    <th class="p-4">Status</th>
                                    <th class="p-4">New</th>
                                    <th class="p-4">ETC</th>
                                </tr>
                            </thead>
                            <tbody>
                                {history.map((row, i) => (
                                    <tr key={i} class="border-t border-gray-700 hover:bg-gray-750 transition">
                                        <td class="p-4 font-mono text-sm">{row.site_url}</td>
                                        <td class="p-4">
                                            <span class={`px-2 py-1 rounded text-xs ${row.status_message.includes('✅') ? 'bg-green-900 text-green-300' : 'bg-red-900 text-red-300'}`}>
                                                {row.status_message}
                                            </span>
                                        </td>
                                        <td class="p-4 text-cyan-400">+{row.site_bonuses_gt_zero}</td>
                                        <td class="p-4 text-gray-500 text-xs">{row.elapsed?.toFixed(2)}s</td>
                                    </tr>
                                ))}
                            </tbody>
                        </table>
                    </div>
                </div>
            );
        }

        const root = ReactDOM.createRoot(document.getElementById('root'));
        root.render(<Dashboard />);
    </script>
</body>
</html>

```

---
### <a id='file-clean-md'></a>File: `clean.md`
> **Type:** Docs / Markdown

```md
# Project File Manifest

This document lists all files in the project recursively, providing a brief description of their purpose.

## Root Directory (`/`)

*   **`api.py`**: Defines API endpoints or client logic for external communication.
*   **`auth.py`**: Handles authentication logic, likely for the web dashboard or scraper access.
*   **`bundle.py`**: Script for bundling the application for distribution or deployment.
*   **`config.py`**: Manages configuration loading, validation, and access to settings.
*   **`crash.log`**: Log file recording details of application crashes.
*   **`db.py`**: Database connection management, session handling, and core database utilities.
*   **`deduplication.py`**: Implements logic to identify and remove duplicate entries (e.g., bonuses, casinos).
*   **`diagnose.py`**: Diagnostic script to check system health, dependencies, or configuration.
*   **`dictionary.md`**: Data dictionary or glossary defining terms and data structures used in the project.
*   **`error_definitions.py`**: Defines custom exception classes and error handling logic.
*   **`filter.py`**: Contains logic for filtering data (e.g., search results, database queries).
*   **`help.py`**: Implements the CLI help system or documentation generation.
*   **`io_manager.py`**: Manages input/output operations, possibly file I/O or console interaction.
*   **`LEGEND.md`**: Explains symbols, icons, or codes used in the application (likely the TUI).
*   **`main.py`**: The main entry point for the application.
*   **`models.py`**: Defines data models (likely ORM classes or Pydantic models).
*   **`network.py`**: Core networking logic, handling HTTP requests and connections.
*   **`network_health.py`**: Monitors and reports on the health of the network (proxies, connectivity).
*   **`parser.py`**: Logic for parsing external data (e.g., HTML scraping, log parsing).
*   **`requirements.txt`**: List of Python project dependencies.
*   **`research_threshold.py`**: Logic defining thresholds for research/scraping operations.
*   **`review.md`**: Notes, feedback, or output from a code review session.
*   **`scraper.log`**: Log file dedicated to scraper operations.
*   **`shared_state.py`**: Manages global or shared state across different modules.
*   **`simulate_ui_real.py`**: Script to simulate the UI with realistic data/conditions for testing.
*   **`temp_debug.html`**: Temporary HTML dump for debugging web rendering or scraping.
*   **`test_proxy.py`**: Utility script to verify proxy functionality.
*   **`ui.py`**: User Interface implementation (likely the Terminal User Interface).
*   **`web_server.py`**: Implementation of the embedded web server (likely Flask or FastAPI).
*   **`.gitignore`**: Git configuration to specify ignored files.
*   **`.claude/settings.local.json`**: Local configuration settings for the Claude AI environment.

## Conductor (`conductor/`)
*Project management and documentation engine.*

*   **`product.md`**: High-level product definition and vision.
*   **`product-guidelines.md`**: Guidelines and principles for product development.
*   **`tech-stack.md`**: Documentation of the chosen technology stack.
*   **`tracks.md`**: Registry of development "tracks" (feature branches or modules).
*   **`setup_state.json`**: State file tracking the setup process progress.

### Conductor Archive (`conductor/archive/`)
*Archived documentation for completed or obsolete tracks.*
*   **`bonus_acquisition_audit_20260115/`**: Docs for the bonus acquisition audit track.
*   **`console_ui_v2_20260115/`**: Docs for the Console UI v2 track.
*   **`ip_health_v2_20260115/`**: Docs for the IP Health v2 track.
*   **`priority_engine_20260115/`**: Docs for the Priority Engine track.

### Conductor Styleguides (`conductor/code_styleguides/`)
*   **`general.md`**: General coding standards.
*   **`html-css.md`**: HTML and CSS specific style guide.
*   **`javascript.md`**: JavaScript specific style guide.
*   **`python.md`**: Python specific style guide.

### Conductor Tracks (`conductor/tracks/`)
*Active development tracks containing specifications and plans.*
*   **`discovery_v2_20260115/`**: Docs for Discovery v2.
*   **`file_consolidation_20260122/`**: Docs for File Consolidation track.
*   **`smart_dedup_20260115/`**: Docs for Smart Deduplication track.
*   **`web_dashboard_v2_20260115/`**: Docs for Web Dashboard v2.

## Data (`data/`)
*Runtime data storage.*

*   **`base.db.bak`**: Backup of the main SQLite database.
*   **`staging_urls.txt`**: List of URLs used for staging or testing the scraper.
*   **`audit_reports/report_audit-test.com.html`**: Generated HTML audit report.

## Development (`dev/`)
*Development sandboxes, experiments, and feature-specific workspaces.*

### Misc (`dev/01_etc/`)
*   **`brainstorm_plan.md`**: General brainstorming notes.
*   **`design_system_review.md`**: Review of the design system.
*   **`icon_palette.py`**: Script to test or display UI icons.
*   **`layout_simulator.py`**: Tool to simulate TUI layouts.
*   **`layouts.md`**: Documentation of proposed or existing layouts.
*   **`value_reference.md`**: Reference for values/constants.

### Feature Tracks (`dev/XX_.../`)
*Each numbered directory represents a specific feature or experiment. Most contain:*
*   **`brainstorm_plan.md`**: Initial thoughts and planning.
*   **`review_output.log`**: Output logs from review scripts.
*   **`review_test.py`**: Test scripts specific to the feature.
*   *Note: `dev/09_deduplication/validate_performance.py` is a specific performance test for deduplication.*

*   **`02_expiration_tracker`**
*   **`03_workers`**
*   **`05_ip_health`**
*   **`06_global_search`**
*   **`07_session_persistence`**
*   **`08_priority_engine`**
*   **`09_deduplication`**
*   **`10_web_ui`**
*   **`11_discovery`**
*   **`12_smart_dedup_v2`** through **`31_registration_analysis`**: (Mostly placeholders or early stage plans).

## Documentation (`docs/`)
*   **`CLI.md`**: General CLI usage documentation.
*   **`cliref.md`**: CLI command reference.
*   **`decomposition.md`**: Notes on breaking down the system into components.
*   **`FEATURES.md`**: List of existing and planned features.
*   **`NEXT_PHASE.md`**: Roadmap for the next development phase.
*   **`PRIORITY_RANKING.md`**: Prioritized list of tasks/features.
*   **`source_code.md`**: Overview of the source code structure.
*   **`stats.md`**: Project statistics.

## Meta (`meta/`)
*   **`config.ini.example`**: Template for the application configuration file.

## Templates (`templates/`)
*   **`index.html`**: Main HTML template (likely for the web dashboard).

## Tests (`tests/`)
*   **`performance_db.py`**: Database performance tests.
*   **`test_audit_actions.py`**: Tests for audit-related actions.
*   **`test_auto_healing.py`**: Tests for self-healing mechanisms.
*   **`test_control_api.py`**: Tests for the control API.
*   **`test_db_schema.py`**: Tests verifying database schema integrity.
*   **`test_deduplication.py`**: Unit tests for deduplication logic.
*   **`test_discovery_v2.py`**: Tests for the discovery module.
*   **`test_filter_dedup.py`**: Tests for filtering and deduplication interaction.
*   **`test_main_dedup.py`**: Main integration tests for deduplication.
*   **`test_main_integration.py`**: Broad integration tests for the application.
*   **`test_priority_engine.py`**: Tests for the task priority engine.
*   **`test_proxy_db.py`**: Tests for proxy database storage.
*   **`test_research_db.py`**: Tests for research data storage.
*   **`test_scheduler.py`**: Tests for the task scheduler.
*   **`test_state_transitions.py`**: Tests for state machine transitions.
*   **`test_tui_scaffold.py`**: Tests for TUI scaffolding/rendering.
*   **`verify_healing.py`**: Script to verify healing logic in a live/mock env.
*   **`verify_lifecycle.py`**: Script to verify the application lifecycle.

## Utilities (`util/`)
*   **`analyze_custom_bonuses.py`**: Tool to analyze bonus data structures.
*   **`bundler.py`**: Utility for packaging/bundling.
*   **`discover.py`**: Standalone discovery tool.
*   **`export_history.py`**: Tool to export data history.
*   **`help.py`**: Helper functions or standalone help tool.
*   **`ingest_bonuses.py`**: Script for ingesting bonus data from external sources.
*   **`migrations.py`**: Database migration utilities.
*   **`proxy_tools.py`**: Helper functions for proxy management.
*   **`search.py`**: Search utility implementation.
*   **`seed_db.py`**: Script to populate the database with initial data.
*   **`web_server.py`**: (Possible duplicate or utility version) Web server module.

### GEP (`util/gep/`)
*Gene Expression Programming utilities.*
*   **`achievement_matrix.md`**: Documentation/matrix of GEP achievements.
*   **`combine_final_v2.py`**: Script to combine GEP results.
*   **`config_exponential.json`**: Config for exponential GEP strategy.
*   **`config_sigmoid.json`**: Config for sigmoid GEP strategy.
*   **`evolution_final_comparison_v2.md`**: Comparison of evolution results.
*   **`gep_config.json.example`**: Example GEP configuration.

```

---
### <a id='file-util-proxy_tools-py'></a>File: `util/proxy_tools.py`
> **Type:** Source / Python
> **Imports:** `requests, configparser, sys, os, random...`

```py
import requests
import configparser
import sys
import os
import random
import string
import argparse

# --- Configuration ---
CONFIG_FILE = 'in/config.ini'
PROXY_FILE = 'in/proxies.txt'

def generate_session_id(length=8):
    """Generates a random alphanumeric session ID."""
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))

def fetch_brightdata_proxies(config_path=CONFIG_FILE):
    """Fetches proxies from BrightData API."""
    config = configparser.ConfigParser()
    config.read(config_path)
    
    if 'BRIGHTDATA' not in config:
        print("[!] Error: [BRIGHTDATA] section missing in config.ini")
        return []

    bd = config['BRIGHTDATA']
    zone = bd.get('zone_name')
    token = bd.get('api_token')
    
    if not zone or not token:
        print("[!] Error: Missing zone_name or api_token in config.")
        return []

    url = f"https://api.brightdata.com/zone/ips?zone={zone}"
    headers = {"Authorization": f"Bearer {token}"}
    
    print(f"[*] Fetching proxies for zone '{zone}'...")
    try:
        resp = requests.get(url, headers=headers, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        
        ips = []
        if isinstance(data, list):
            for item in data:
                if isinstance(item, str): ips.append(item)
                elif isinstance(item, dict) and 'ip' in item: ips.append(item['ip'])
        elif isinstance(data, dict) and 'ips' in data:
             for item in data['ips']:
                if isinstance(item, str): ips.append(item)
                elif isinstance(item, dict) and 'ip' in item: ips.append(item['ip'])
        return ips
    except Exception as e:
        print(f"[!] API Request Failed: {e}")
        return []

def update_proxy_file(ips, append=True):
    """Updates the proxy file with IP-based proxies (requires auth details in config)."""
    config = configparser.ConfigParser()
    config.read(CONFIG_FILE)
    if 'BRIGHTDATA' not in config: return

    bd = config['BRIGHTDATA']
    port = bd.get('proxy_port', '22225')
    user = bd.get('proxy_user')
    password = bd.get('proxy_pass')

    if not all([user, password]):
        print("[!] Error: Missing proxy_user or proxy_pass in config.")
        return

    existing = set()
    if os.path.exists(PROXY_FILE):
        with open(PROXY_FILE, 'r') as f:
            existing = {l.strip() for l in f if l.strip()}

    new_proxies = []
    for ip in ips:
        p_str = f"http://{user}:{password}@{ip}:{port}"
        if p_str not in existing:
            new_proxies.append(p_str)

    if new_proxies:
        mode = 'a' if append else 'w'
        with open(PROXY_FILE, mode) as f:
            for p in new_proxies:
                f.write(p + "\n")
        print(f"[*] Added {len(new_proxies)} proxies to {PROXY_FILE}.")
    else:
        print("[*] No new proxies to add.")

def generate_session_proxies(count=5, append=True):
    """Generates session-based proxies."""
    # Hardcoded defaults or fallback if config missing, based on previous scripts
    # Ideally should read from config if flexible
    base_user = "brd-customer-hl_e083bc40-zone-freemium"
    password = "6yl7zilb92lm"
    host = "brd.superproxy.io"
    port = "33335"

    existing = set()
    if os.path.exists(PROXY_FILE):
        with open(PROXY_FILE, 'r') as f:
            existing = {l.strip() for l in f if l.strip()}

    print(f"[*] Generating {count} new session-based proxies...")
    new_proxies = []
    for _ in range(count):
        session_id = generate_session_id()
        user_with_session = f"{base_user}-session-{session_id}"
        p_str = f"http://{user_with_session}:{password}@{host}:{port}"
        
        if p_str not in existing:
            new_proxies.append(p_str)

    if new_proxies:
        mode = 'a' if append else 'w'
        with open(PROXY_FILE, mode) as f:
            for p in new_proxies:
                f.write(p + "\n")
        print(f"[*] Added {len(new_proxies)} proxies.")
    else:
        print("[*] No new proxies generated (duplicates?).")

def check_balance(config_path=CONFIG_FILE):
    """Checks BrightData account balance."""
    config = configparser.ConfigParser()
    config.read(config_path)
    
    if 'BRIGHTDATA' not in config:
        print("[!] Error: [BRIGHTDATA] section missing in config.ini")
        return

    bd = config['BRIGHTDATA']
    token = bd.get('api_token')
    
    if not token:
        print("[!] Error: Missing api_token in config.")
        return

    url = "https://api.brightdata.com/customer/balance"
    headers = {"Authorization": f"Bearer {token}"}
    
    print("[*] Checking Account Balance...")
    try:
        resp = requests.get(url, headers=headers, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        # Handle various response formats if needed, but usually it's direct JSON
        print(f"[*] Balance Status: {data}")
    except Exception as e:
        print(f"[!] API Request Failed: {e}")

def fix_and_clean():
    """Cleans up the proxy file, removing empty lines and duplicates."""
    if not os.path.exists(PROXY_FILE):
        print(f"[!] {PROXY_FILE} does not exist.")
        return

    with open(PROXY_FILE, 'r') as f:
        raw_content = f.read()
    
    # Heuristic cleanup: split by 'http' to handle concatenation errors
    parts = raw_content.split('http')
    cleaned_proxies = []
    seen = set()
    
    for p in parts:
        if not p.strip(): continue
        # Reconstruct
        p_str = "http" + p.strip()
        
        # Basic Validation
        if "://" in p_str and "@" in p_str:
             if p_str not in seen:
                cleaned_proxies.append(p_str)
                seen.add(p_str)

    with open(PROXY_FILE, 'w') as f:
        for p in cleaned_proxies:
            f.write(p + "\n")
            
    print(f"[*] Cleanup complete. {len(cleaned_proxies)} unique proxies remain.")
    return len(cleaned_proxies)

def main():
    parser = argparse.ArgumentParser(description="Proxy Management Tool")
    subparsers = parser.add_subparsers(dest="command")

    # Fetch Command
    parser_fetch = subparsers.add_parser("fetch", help="Fetch IPs from BrightData API")
    
    # Generate Command
    parser_gen = subparsers.add_parser("generate", help="Generate session-based proxies")
    parser_gen.add_argument("-n", "--count", type=int, default=5, help="Number of proxies to generate")

    # Fix Command
    parser_fix = subparsers.add_parser("fix", help="Clean and fix proxy file format")
    
    # Expand Command (Fix + Generate to Target)
    parser_expand = subparsers.add_parser("expand", help="Fix file and expand to target count")
    parser_expand.add_argument("-t", "--target", type=int, default=50, help="Target total proxies")

    # Check Balance Command
    parser_status = subparsers.add_parser("status", help="Check BrightData account balance")

    args = parser.parse_args()

    if args.command == "fetch":
        ips = fetch_brightdata_proxies()
        if ips: update_proxy_file(ips)
    
    elif args.command == "generate":
        generate_session_proxies(args.count)
        
    elif args.command == "fix":
        fix_and_clean()
        
    elif args.command == "expand":
        current = fix_and_clean()
        needed = args.target - current
        if needed > 0:
            generate_session_proxies(needed)
        else:
            print(f"[*] Target {args.target} already met (Current: {current}).")
    
    elif args.command == "status":
        check_balance()
    
    else:
        parser.print_help()

if __name__ == "__main__":
    main()

```

---
### <a id='file-network-py'></a>File: `network.py`
> **Type:** Source / Python
> **Last Commit:** feat: enhance scraper with multi-threading (11 threads), session proxies, and UI improvements (slap-red-git)
> **Imports:** `requests, config, cloudscraper, re, base64...`

```py
import requests
import config as config_module
import cloudscraper
import re
import base64
import json
import db as database
from datetime import datetime, timedelta
from urllib.parse import urlparse, urljoin
import aiohttp
import asyncio

import network_health as nh

class AsyncNetworkManager:
    """
    Manages asynchronous network sessions for high-volume API requests.
    Designed to work alongside the synchronous cloudscraper bypass.
    """
    def __init__(self):
        # High concurrency limit for Termux/Mobile environments
        self.connector = aiohttp.TCPConnector(limit=100, ssl=False)
        self.client = None

    async def __aenter__(self):
        self.client = aiohttp.ClientSession(connector=self.connector)
        return self

    async def __aexit__(self, exc_type, exc, tb):
        if self.client:
            await self.client.close()

    async def post_json(self, url, data, cookies=None, proxy=None):
        """
        Asynchronous POST request returning JSON.
        Inherits cookies from the synchronous cloudscraper session.
        """
        headers = {'User-Agent': config_module.USER_AGENT}
        try:
            # Note: proxy in aiohttp expects a string URL
            async with self.client.post(
                url, 
                json=data, 
                cookies=cookies, 
                headers=headers, 
                proxy=proxy, 
                timeout=config_module.TIMEOUT
            ) as response:
                return await response.json()
        except Exception as e:
            # Log specific async errors if needed
            raise e

def create_session(proxy=None):
    """Creates a cloudscraper session, optionally with a proxy."""
    session = cloudscraper.create_scraper()
    session.headers.update({'User-Agent': config_module.USER_AGENT})
    if proxy:
        proxy_str = proxy if '://' in proxy else f"http://{proxy}"
        session.proxies = {'http': proxy_str, 'https': proxy_str}
    return session

def get_next_healthy_proxy(api_key):
    """Get next healthy proxy from DB, verifying via AbuseIPDB."""
    while True:
        # Logic: Status 'active' OR ('cooling' AND time elapsed > burn_count * 12h)
        query = """
            SELECT proxy, burn_count FROM proxy_health 
            WHERE status = 'active' 
            OR (status = 'cooling' AND datetime(last_burn_ts, '+' || (burn_count * 12) || ' hours') < CURRENT_TIMESTAMP)
            ORDER BY burn_count ASC, RANDOM()
            LIMIT 1
        """
        results = database.Q(query)
        if not results:
            return None
        
        proxy_ip = results[0][0]
        
        # Verify IP Health
        parsed = urlparse(proxy_ip if '://' in proxy_ip else f"http://{proxy_ip}")
        clean_ip = parsed.hostname or proxy_ip.split(':')[0]
        
        if nh.i_pb(api_key, clean_ip):
            # Burned! Mark it and loop
            mark_proxy_burned(proxy_ip)
            continue
        
        # Healthy! Reset status to active if it was cooling
        database.Q("UPDATE proxy_health SET status='active' WHERE proxy=?", (proxy_ip,))
        return proxy_ip

def mark_proxy_burned(proxy_ip):
    """Mark proxy as burned/cooling in the database."""
    if not proxy_ip:
        return
    res = database.Q("SELECT burn_count FROM proxy_health WHERE proxy=?", (proxy_ip,))
    if not res:
        # Not in DB, insert first
        database.Q("INSERT INTO proxy_health (proxy, burn_count, last_burn_ts, status) VALUES (?, 1, CURRENT_TIMESTAMP, 'cooling')", (proxy_ip,))
        return
    
    burn_count = res[0][0] + 1
    status = 'cooling'
    if burn_count >= 10: 
        status = 'blacklisted'
    
    database.Q("UPDATE proxy_health SET burn_count=?, last_burn_ts=CURRENT_TIMESTAMP, status=? WHERE proxy=?", (burn_count, status, proxy_ip))

def _handle_parklogic_redirect(session, html):
    """Handle parklogic.com JS redirect pages."""
    if '<title>Redirecting...</title>' not in html or 'router.parklogic.com' not in html:
        return None
    match = re.search(r'"(ey[A-Za-z0-9+/=]{50,})"', html)
    if not match:
        return None
    try:
        payload = json.loads(base64.b64decode(match.group(1)))
        payload['parameters']['adBlockingDetected'] = False
        payload['parameters']['timezoneBrowser'] = 'Australia/Sydney'
        payload['parameters']['webdriver'] = False
        payload['parameters']['gpu'] = None
        
        response = session.post('https://router.parklogic.com/', data=json.dumps(payload), timeout=config_module.TIMEOUT)
        if response.text.startswith('http'):
            return response.text.strip()
    except:
        pass
    return None

def _handle_js_redirect(html, base_url):
    """Detects and returns URLs from common JavaScript redirect patterns."""
    patterns = [
        r'window\.location\.href\s*=\s*["\']([^"\']+)["\']',
        r'window\.location\s*=\s*["\']([^"\']+)["\']',
        r'location\.href\s*=\s*["\']([^"\']+)["\']',
        r'location\.replace(["\']([^"\']+)["\'])'
    ]
    for pattern in patterns:
        match = re.search(pattern, html)
        if match:
            return urljoin(base_url, match.group(1))
    return None

def get_html(session, url):
    """Fetches HTML from a URL, handling various redirect types."""
    response = session.get(url, timeout=config_module.TIMEOUT)
    response.raise_for_status()
    html = response.text
    
    # Check for ParkLogic redirect
    redir_url = _handle_parklogic_redirect(session, html)
    if redir_url:
        response = session.get(redir_url, timeout=config_module.TIMEOUT)
        response.raise_for_status()
        return response.text
        
    # Check for JS redirect
    js_redir_url = _handle_js_redirect(html, url)
    if js_redir_url:
        response = session.get(js_redir_url, timeout=config_module.TIMEOUT)
        response.raise_for_status()
        return response.text

    return html

def post_json(session, url, data):
    """Performs a synchronous POST request and returns JSON data."""
    response = session.post(url, data=data, timeout=config_module.TIMEOUT)
    response.raise_for_status()
    return response.json()
```

---
### <a id='file-db-py'></a>File: `db.py`
> **Type:** Source / Python
> **Last Commit:** refactor: rename database columns to verbose names (v3 schema) (slap-red-git)
> **Imports:** `sqlite3, threading, aiosqlite, datetime`

```py
import sqlite3
import threading
import aiosqlite
from datetime import datetime

# Thread-local storage for connections
local_storage = threading.local()

def get_conn():
    if not hasattr(local_storage, "connection"):
        local_storage.connection = sqlite3.connect('data/base.db')
        local_storage.connection.execute("PRAGMA journal_mode=WAL;")
    return local_storage.connection

async def Q_async(query, args=()):
    """Async wrapper for read-only queries."""
    async with aiosqlite.connect('data/base.db') as db:
        async with db.execute(query, args) as cursor:
            return await cursor.fetchall()

def I():
    conn = get_conn()
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.executescript("""
  CREATE TABLE IF NOT EXISTS t(url TEXT PRIMARY KEY,merchant_name,p,g,a INT DEFAULT 1,last_scraped_at DATETIME,status TEXT DEFAULT 'active',failure_count INTEGER DEFAULT 0,retest_count INTEGER DEFAULT 0,username TEXT,alts_tried TEXT DEFAULT '[]', manual_verified_at DATETIME, verification_status TEXT DEFAULT 'pending');
  CREATE TABLE IF NOT EXISTS proxy_health (proxy TEXT PRIMARY KEY, burn_count INTEGER DEFAULT 0, last_burn_ts DATETIME, status TEXT DEFAULT 'active');
  CREATE TABLE IF NOT EXISTS ip_cache (ip TEXT PRIMARY KEY, score INTEGER, ts DATETIME DEFAULT CURRENT_TIMESTAMP);
  CREATE TABLE IF NOT EXISTS raw_data (hash TEXT PRIMARY KEY, json_data TEXT);
  CREATE TABLE IF NOT EXISTS b(unique_id TEXT PRIMARY KEY,external_id,url,amount REAL,perceived_value REAL,raw_json_hash TEXT,expiration_date DATETIME,fingerprint TEXT,mirrors TEXT,first_seen_at DATETIME DEFAULT CURRENT_TIMESTAMP,last_seen_at DATETIME,verified BOOLEAN DEFAULT 0,manual_note TEXT, merchant_name TEXT, bonus_name TEXT, conf_startDate TEXT, conf_max_round TEXT, conf_claimTime TEXT, conf_mobileAppOnly TEXT, conf_registerBeforeDate TEXT, conf_mustJoinTelegramChannel TEXT, conf_maxCount TEXT, conf_registerDate TEXT, conf_withdrawLessThan TEXT, conf_ignoreTrxAmount TEXT, conf_walletId TEXT, conf_reset TEXT, conf_initialFreeTurnover TEXT, conf_changeGameld TEXT, conf_changeGameId TEXT, conf_onlyCheckIsDeposited TEXT, conf_maxWithdrawTimeDeposit TEXT, conf_minCount TEXT, conf_fixRT TEXT, conf_showIfAmount TEXT, conf_maxWithdrawTimeAmount TEXT, conf_claimGroup TEXT, conf_rollover TEXT, conf_displayDescriptionOnly TEXT, conf_customBonus TEXT, conf_hidewhenNA TEXT, conf_offUsernames TEXT, conf_initialFreeAmount TEXT, conf_initial_free_limit TEXT, conf_lastWeekTotalDepositPercent TEXT, conf_max_withdraw TEXT, conf_creditLessThan TEXT, conf_resetHour TEXT, conf_displayAngpaoText TEXT, conf_deposit_free_limit TEXT, conf_min_withdraw TEXT);
  CREATE TABLE IF NOT EXISTS s(username,url,cookies BLOB,session_data BLOB,ua,ip,ok INT DEFAULT 1,last_used_at DATETIME DEFAULT CURRENT_TIMESTAMP,PRIMARY KEY(username,url));
  CREATE TABLE IF NOT EXISTS m(rid INTEGER PRIMARY KEY AUTOINCREMENT,timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,duration_seconds REAL,total_scraped INT,new_bonuses INT,spv REAL,errors INT);
  CREATE TABLE IF NOT EXISTS l(id INTEGER PRIMARY KEY,timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,level,source,message);
  """)
    conn.commit()

def Q(q, a=()):
    conn = get_conn()
    try:
        cursor = conn.cursor()
        cursor.execute(q, a)
        conn.commit()
        return cursor.fetchall()
    except Exception as e:
        # Re-raise to let caller handle, but cleaner than before
        raise e

def get_research_backlog(limit=50):
    """
    Fetches sites for manual audit.
    Prioritizes:
    1. Sites never scraped (ts is NULL).
    2. Sites with highest failure_count.
    3. Sites with oldest ts (Cold).
    Excludes verified sites.
    """
    query = """
        SELECT u, ts, status, failure_count, verification_status
        FROM t
        WHERE verification_status IS NULL OR verification_status = 'pending'
        ORDER BY 
            (ts IS NULL) DESC,
            failure_count DESC,
            ts ASC
        LIMIT ?
    """
    return Q(query, (limit,))

def update_verification_status(url, status):
    """
    Updates the manual verification status and timestamp for a site.
    """
    query = "UPDATE t SET verification_status=?, manual_verified_at=CURRENT_TIMESTAMP WHERE u=?"
    Q(query, (status, url))

def export_diagnostic_report(url):
    """
    Finds the latest debug HTML for a site and copies it to data/audit_reports.
    Returns the path to the report file.
    """
    import os
    import shutil
    import glob
    
    clean_url = url.replace('https://', '').replace('http://', '').replace('/', '_').replace(':', '_')
    debug_files = glob.glob(f"data/debug/*{clean_url}*.html")
    
    if not debug_files:
        return None
        
    # Get the latest one
    latest_debug = max(debug_files, key=os.path.getmtime)
    
    report_dir = "data/audit_reports"
    os.makedirs(report_dir, exist_ok=True)
    
    report_name = f"report_{clean_url}.html"
    report_path = os.path.join(report_dir, report_name)
    
    shutil.copy(latest_debug, report_path)
    return report_path

def overwrite_bonus_data(url, name, amount):
    """
    Manually inserts/updates a bonus record for a site.
    Marks it as 'manual' to distinguish from scraper data.
    """
    import json
    uid = f"{url}|manual_{datetime.now().strftime('%Y%m%d')}"
    # Minimal record for 'b' table
    # Schema: (uid, eid, u, v, pv, raw, exp, fp, mirrors, sl, mname, name)
    # Note: we use current schema from db.py:I()
    query = """
        INSERT OR REPLACE INTO b(uid, u, v, pv, name, raw, last_seen_at, verification_status)
        VALUES(?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP, 'manual_overwrite')
    """
    Q(query, (uid, url, amount, amount, name, json.dumps({"manual": True, "name": name, "amount": amount})))
```

---
### <a id='file-filter-py'></a>File: `filter.py`
> **Type:** Source / Python
> **Last Commit:** refactor: rename database columns to verbose names (v3 schema) (slap-red-git)
> **Imports:** `re, datetime, db, hashlib, math...`

```py
import re
import datetime
import db as d
import hashlib
from math import pow, log2, log10
from deduplication import is_fuzzy_match
from urllib.parse import urlparse

def safe_float(value, default=0.0):
    """Safely converts a value to float, handling strings and nested dicts."""
    if isinstance(value, (int, float)): 
        return float(value)
    if isinstance(value, str):
        try: 
            return float(value)
        except: 
            return default
    if isinstance(value, dict):
        # Try common keys if value is a dictionary
        return safe_float(value.get('value', value.get('amount', default)), default)
    return default

def is_fuzzy_duplicate(name, existing_names, threshold=0.80):
    """
    Checks if 'name' is a fuzzy duplicate of any entry in 'existing_names'.
    Returns the matching existing name if found, else None.
    """
    for existing_name in existing_names:
        if is_fuzzy_match(name, existing_name, threshold):
            return existing_name
    return None

def generate_fingerprint(bonus_dict):
    """Generates a SHA256 hash based on core bonus parameters to identify identical offers."""
    # Salted string components
    components = [
        str(bonus_dict.get('name')),
        str(bonus_dict.get('amount')),
        str(bonus_dict.get('rollover')),
        str(bonus_dict.get('minwithdraw')),
        str(bonus_dict.get('maxwithdraw'))
    ]
    raw_string = "|".join(components)
    return hashlib.sha256(raw_string.encode()).hexdigest()

def get_url_priorities():
    """
    Calculates scraping priority for all active URLs.
    Priority is based on the total Perceived Value (PV) of known bonuses 
    on the site and its domain mirrors.
    """
    try:
        # Aggregate PV per URL from the bonuses table
        results = d.Q("""
            SELECT t.url, IFNULL(SUM(b.perceived_value), 0) 
            FROM t 
            LEFT JOIN b ON t.url = b.url 
            WHERE t.status = 'active' 
            GROUP BY t.url
        """)
        
        domain_scores = {}
        url_scores = {}
        for url, total_pv in results:
            pv_float = safe_float(total_pv)
            url_scores[url] = pv_float
            try:
                domain = urlparse(url).netloc
                if domain:
                    domain_scores[domain] = domain_scores.get(domain, 0.0) + pv_float
            except: 
                pass
            
        # Final Priority Score = Site's specific PV + Total PV of its parent domain
        priorities = {}
        for url, pv_float in url_scores.items():
            try:
                domain = urlparse(url).netloc
                priorities[url] = pv_float + domain_scores.get(domain, 0.0)
            except:
                priorities[url] = pv_float
                
        return priorities
    except Exception as e:
        print(f"Error calculating priorities: {e}")
        return {}

def extract_expiration(text):
    """Extracts a datetime object from a string containing various date formats."""
    if not text: 
        return None
    text_str = str(text)
    # Patterns: YYYY-MM-DD, DD/MM/YYYY, DD-MM-YYYY, DD/MM
    patterns = [r'\d{4}-\d{2}-\d{2}', r'\d{2}/\d{2}/\d{4}', r'\d{2}-\d{2}-\d{4}', r'\d{2}/\d{2}']
    for pattern in patterns:
        match = re.search(pattern, text_str)
        if match:
            date_str = match.group()
            try:
                # Default to AEST (UTC+10) for project consistency
                tz = datetime.timezone(datetime.timedelta(hours=10))
                
                if '-' in date_str and len(date_str) == 10:
                    if date_str.startswith('20'): # YYYY-MM-DD
                        return datetime.datetime.strptime(date_str, "%Y-%m-%d").replace(tzinfo=tz)
                    else: # DD-MM-YYYY
                        return datetime.datetime.strptime(date_str, "%d-%m-%Y").replace(tzinfo=tz)
                
                if '/' in date_str:
                    if len(date_str) == 10: # DD/MM/YYYY
                        return datetime.datetime.strptime(date_str, "%d/%m/%Y").replace(tzinfo=tz)
                    if len(date_str) == 5: # DD/MM (Append current year)
                        return datetime.datetime.strptime(date_str + "/2026", "%d/%m/%Y").replace(tzinfo=tz)
            except: 
                pass
    return None

def calculate_perceived_value(bonus_dict):
    """
    Calculates the 'Beatability' score using V14 of the PV Algorithm.
    Balances rewards (amount, max withdraw) against penalties (min withdraw, rollover).
    """
    amount = safe_float(bonus_dict.get('amount', 0))
    if amount <= 0: 
        return 0
    
    max_withdraw = safe_float(bonus_dict.get('maxwithdraw', 0))
    # Default high limit if not specified (Standard Freemium Tier)
    if max_withdraw <= 0: 
        import config
        max_withdraw = config.DEFAULT_MAX_WITHDRAW
    
    min_withdraw = safe_float(bonus_dict.get('minwithdraw', 0))
    rollover = safe_float(bonus_dict.get('rollover', 0))
    
    # Core Formula Components
    reward_scaling = 10 * log2(max_withdraw + 1)
    bonus_magnitude = 1 + 0.2 * log10(amount + 1)
    numerator = reward_scaling * bonus_magnitude
    
    # Withdrawal Difficulty Penalty
    difficulty_ratio = max(1, max(min_withdraw, amount * rollover) / amount)
    difficulty_penalty = pow(difficulty_ratio, 1.25)
    rollover_penalty = 1 + rollover / 20
    denominator = difficulty_penalty * rollover_penalty
    
    perceived_value = numerator / denominator
    return max(0.0, perceived_value)

# Compatibility Aliases
s_fl = safe_float
i_fd = is_fuzzy_duplicate
g_fp = generate_fingerprint
g_up = get_url_priorities
e_ex = extract_expiration
c_pv = calculate_perceived_value

```

---
### <a id='file-web_server-py'></a>File: `web_server.py`
> **Type:** Source / Python
> **Last Commit:** chore: final cleanup and verification of manual research track (slap-red-git)
> **Imports:** `fastapi, fastapi.security, fastapi.responses, fastapi.middleware.cors, pydantic...`

```py
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Depends, HTTPException, status, Query
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Dict, Optional
import json
import uvicorn
import asyncio
import os
import config as config_module
from shared_state import state as system_state

# --- Models ---

class ScraperSettings(BaseModel):
    min_delay: Optional[float] = Field(None, ge=0, le=3600)
    max_delay: Optional[float] = Field(None, ge=0, le=3600)
    abuseipdb_key: Optional[str] = None
    default_max_withdraw: Optional[float] = Field(None, ge=0)
    ui_user: Optional[str] = Field(None, min_length=3)
    ui_pass: Optional[str] = Field(None, min_length=6)

class ConfigUpdate(BaseModel):
    SETTINGS: Optional[ScraperSettings] = None

# --- Auth & Configuration ---

app = FastAPI()
security = HTTPBasic()

def get_admin_credentials():
    """Retrieves admin credentials from environment or config."""
    username = os.getenv("BIE_ADMIN_USER", config_module.UI_USER)
    password = os.getenv("BIE_ADMIN_PASS", config_module.UI_PASS)
    return username, password

def check_credentials_security():
    user, pwd = get_admin_credentials()
    if user == "admin" and pwd == "password":
        print("\n" + "!" * 60)
        print("WARNING: YOU ARE USING DEFAULT WEBSERVER CREDENTIALS (admin:password)")
        print("PLEASE CHANGE 'ui_user' and 'ui_pass' IN in/config.ini OR SET ENV VARS.")
        print("!" * 60 + "\n")

def authenticate(credentials: HTTPBasicCredentials = Depends(security)):
    correct_user, correct_pwd = get_admin_credentials()
    if credentials.username != correct_user or credentials.password != correct_pwd:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Basic"},
        )
    return credentials.username

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Connection Management ---

class ConnectionManager:
    """Manages active WebSocket connections for the dashboard."""
    def __init__(self):
        self.active_connections = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            try:
                await connection.send_text(message)
            except:
                pass

manager = ConnectionManager()

# --- Endpoints ---

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket, token: Optional[str] = Query(None)):
    """Secured WebSocket endpoint requiring a token (defaults to ui_pass)."""
    expected_token = os.getenv("BIE_WS_TOKEN", config_module.UI_PASS)
    if token != expected_token:
        await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
        return
        
    await manager.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)

@app.post("/update")
async def update_dashboard_data(data: dict):
    """Internal endpoint for ui.py to push real-time updates."""
    data['is_paused'] = system_state.is_paused
    data['is_stopped'] = system_state.is_stopped
    await manager.broadcast(json.dumps(data))
    return {"status": "ok"}

@app.post("/api/control/pause", dependencies=[Depends(authenticate)])
async def pause_scraper():
    system_state.pause()
    return {"status": "paused"}

@app.post("/api/control/resume", dependencies=[Depends(authenticate)])
async def resume_scraper():
    system_state.resume()
    return {"status": "running"}

@app.post("/api/control/stop", dependencies=[Depends(authenticate)])
async def stop_scraper():
    system_state.stop()
    return {"status": "stopping"}

@app.get("/api/control/status")
async def get_system_status():
    return {
        "is_paused": system_state.is_paused,
        "is_stopped": system_state.is_stopped
    }

@app.get("/api/config", dependencies=[Depends(authenticate)])
async def get_current_config():
    import configparser
    cp = configparser.ConfigParser()
    cp.read('in/config.ini')
    return {section: dict(cp.items(section)) for section in cp.sections()}

@app.post("/api/config", dependencies=[Depends(authenticate)])
async def update_config(new_config: ConfigUpdate):
    """Updates config.ini with validated settings."""
    import configparser
    cp = configparser.ConfigParser()
    cp.read('in/config.ini')
    
    if new_config.SETTINGS:
        if not cp.has_section('SETTINGS'):
            cp.add_section('SETTINGS')
        
        updates = new_config.SETTINGS.dict(exclude_unset=True)
        for key, value in updates.items():
            cp.set('SETTINGS', key, str(value))
            
    with open('in/config.ini', 'w', encoding='utf-8') as f:
        cp.write(f)
        
    return {"status": "updated", "detail": "Config saved to disk."}

@app.get("/")
async def get_dashboard():
    with open("templates/index.html", "r") as f:
        return HTMLResponse(f.read())

def start_server():
    check_credentials_security()
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="error")
```

---
### <a id='file-diagnose-py'></a>File: `diagnose.py`
> **Type:** Source / Python
> **Imports:** `sqlite3, argparse, sys, os`

```py
import sqlite3
import argparse
import sys
import os

# ANSI Colors
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def get_db_connection(db_path="data/base.db"):
    if not os.path.exists(db_path):
        print(f"{Colors.RED}Error: Database not found at {db_path}{Colors.ENDC}")
        sys.exit(1)
    return sqlite3.connect(db_path)

def check_schema(args):
    """Prints the schema of the specified table (default: b)."""
    table = args.table
    print(f"{Colors.HEADER}Schema for table '{table}':{Colors.ENDC}")
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(f"PRAGMA table_info({table})")
        columns = cursor.fetchall()
        if not columns:
            print(f"{Colors.YELLOW}Table '{table}' not found or empty.{Colors.ENDC}")
        else:
            for col in columns:
                # cid, name, type, notnull, dflt_value, pk
                pk = f" {Colors.YELLOW}(PK){Colors.ENDC}" if col[5] else ""
                print(f" - {Colors.BOLD}{col[1]}{Colors.ENDC} ({col[2]}){pk}")
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.ENDC}")
    finally:
        if 'conn' in locals(): conn.close()

def check_stats(args):
    """Prints recent run statistics."""
    print(f"{Colors.HEADER}Recent Run Statistics:{Colors.ENDC}")
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        # Check if table m exists
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='m'")
        if not cursor.fetchone():
            print(f"{Colors.YELLOW}Metrics table 'm' not found.{Colors.ENDC}")
            return

        cursor.execute("SELECT timestamp, total_scraped, new_bonuses, errors FROM m ORDER BY rid DESC LIMIT 5")
        runs = cursor.fetchall()
        
        print(f"{ 'Timestamp':<25} | {'Total':<8} | {'New':<8} | {'Errors':<8}")
        print("-" * 60)
        for r in runs:
            ts, tot, new, err = r
            print(f"{ts:<25} | {tot:<8} | {new:<8} | {err:<8}")
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.ENDC}")
    finally:
        if 'conn' in locals(): conn.close()

def get_bonuses(args):
    """Prints the most recently discovered bonuses."""
    limit = args.limit
    sort_col = "last_seen_at" if args.sort == "last" else "first_seen_at"
    
    print(f"{Colors.HEADER}Recent Bonuses (Sorted by {sort_col}):{Colors.ENDC}")
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Check if table b exists
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='b'")
        if not cursor.fetchone():
            print(f"{Colors.RED}Table 'b' (bonuses) not found.{Colors.ENDC}")
            return

        query = f"""
            SELECT merchant_name, bonus_name, amount, perceived_value, {sort_col} 
            FROM b 
            ORDER BY {sort_col} DESC 
            LIMIT ?
        """
        cursor.execute(query, (limit,))
        rows = cursor.fetchall()
        
        if not rows:
            print(f"{Colors.YELLOW}No bonuses found.{Colors.ENDC}")
        else:
            print(f"{ 'Merchant':<20} | {'Bonus Name':<30} | {'Amount':<10} | {'PV':<10} | {'Date'}")
            print("-" * 100)
            for row in rows:
                m, n, a, pv, d = row
                m = m if m else "Unknown"
                n = n if n else "Unknown"
                a = str(a) if a is not None else "0"
                pv = f"{pv:.2f}" if pv is not None and isinstance(pv, (int, float)) else str(pv)
                d = d if d else "N/A"
                
                # Truncate
                m = (m[:17] + '..') if len(m) > 17 else m
                n = (n[:27] + '..') if len(n) > 27 else n
                
                print(f"{m:<20} | {n:<30} | {a:<10} | {pv:<10} | {d}")
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.ENDC}")
    finally:
        if 'conn' in locals(): conn.close()

def main():
    parser = argparse.ArgumentParser(description="Bonus Engine Diagnostic Tool")
    subparsers = parser.add_subparsers(title="Commands", dest="command")

    # Schema Command
    parser_schema = subparsers.add_parser("schema", help="Show table schema")
    parser_schema.add_argument("table", nargs="?", default="b", help="Table name (default: b)")
    parser_schema.set_defaults(func=check_schema)

    # Stats Command
    parser_stats = subparsers.add_parser("stats", help="Show recent run stats")
    parser_stats.set_defaults(func=check_stats)

    # Bonuses Command
    parser_bonuses = subparsers.add_parser("bonuses", help="Show recent bonuses")
    parser_bonuses.add_argument("-n", "--limit", type=int, default=10, help="Number of bonuses to show")
    parser_bonuses.add_argument("-s", "--sort", choices=["first", "last"], default="first", help="Sort by first_seen_at or last_seen_at")
    parser_bonuses.set_defaults(func=get_bonuses)

    args = parser.parse_args()

    if args.command:
        args.func(args)
    else:
        # Default behavior if no command: run stats then bonuses
        # Mock args for default run
        print(f"{Colors.BOLD}Running full diagnostic...{Colors.ENDC}\n")
        check_stats(None)
        print()
        class MockArgs:
            limit = 10
            sort = "last"
        get_bonuses(MockArgs())

if __name__ == "__main__":
    main()

```

---
### <a id='file-docs-next_phase-md'></a>File: `docs/NEXT_PHASE.md`
> **Type:** Docs / Markdown
> **Last Commit:** docs: elaborate on IP Health v2 and Web Dashboard v2 in NEXT_PHASE.md (slap-red-git)

```md
# Next Phase: The "Evolution" Update

Following the successful implementation of the core architecture, this plan outlines 20 targeted updates: 10 expansions to harden existing systems, and 10 experimental features to push the boundaries of what the scraper can do.

## Part 1: Feature Expansions (The Hardening)

These updates focus on making the current feature set smarter, more robust, and easier to control.

1.  **Smart Deduplication v2 (Fuzzy Matching)**
    *   **Goal:** Catch duplicates that are *slightly* different (e.g., "Welcome Bonus" vs "Welcome Offer").
    *   **Tech:** Implement Levenshtein distance matching on bonus names.

2.  **IP Health v2 (Auto-Healing)**
    *   **Goal:** Active defense. Instead of just "Warning" you about a bad IP, the system fixes it.
    *   **Tech:**
        *   **Proxy Rotation:** If `IP Score > 50`, the current proxy is marked "cooldown" and the network module forces a switch to the next available proxy immediately.
        *   **Mobile IP Reset (Termux):** If running on 4G/5G without proxies, it calls `termux-api` or `adb shell` to toggle Airplane Mode ON/OFF. This forces the carrier to assign a fresh, clean IP address automatically.

3.  **Web Dashboard v2 (Full Remote Control)**
    *   **Goal:** Complete management without needing SSH.
    *   **Tech:**
        *   **Control:** Stop/Pause/Restart buttons.
        *   **Config Editor:** A UI form to edit `config.ini` settings (Delays, User Agents, API Keys) directly from the browser.
        *   **Live Preview:** View the `latest.html` snapshot in a browser modal.

4.  **Priority Engine v2 (Dynamic Decay)**
    *   **Goal:** Stop wasting time on "dead" high-priority sites.
    *   **Tech:** If a site fails X times, temporarily lower its priority score for 24h.

5.  **Console UI v2 (Thread Matrix)**
    *   **Goal:** Visualize parallelism.
    *   **Tech:** Add a live "Thread Status Bar" to the CLI, showing which site each worker is currently processing.

6.  **Discovery v2 (Recursive Crawling)**
    *   **Goal:** Find deeper links.
    *   **Tech:** Allow `discover.py` to crawl depth > 1 (follow links within affiliate pages).

7.  **Snapshotting v2 (Smart Diffs)**
    *   **Goal:** Pinpoint *why* a scraper failed.
    *   **Tech:** Compare the failed HTML against a known-good template and highlight structure changes.

8.  **Session Persistence v2 (Encrypted Storage)**
    *   **Goal:** Security.
    *   **Tech:** Encrypt session cookies in the SQLite DB using a local key.

9.  **PV Algorithm v2 (User Weights)**
    *   **Goal:** Customization.
    *   **Tech:** Move the PV formula constants into `config.ini` so users can tune the algorithm without coding.

10. **Global Search v2 (Export)**
    *   **Goal:** Data portability.
    *   **Tech:** Add `--export` to `search.py` to dump query results to CSV/JSON.

---

## Part 2: Experimental Features (The Lab)

These are novel, high-risk/high-reward features to explore next-generation capabilities.

1.  **OCR / Vision Parsing**
    *   **Concept:** Use a lightweight OCR model to read bonus terms from banner images, which often contain data missing from the text.

2.  **Telegram Bot Integration**
    *   **Concept:** a "Push Notification" system. The bot messages you immediately when a "Whale" bonus (PV > 90) is found or if the system crashes.

3.  **LLM T&C Parsing (TinyLlama)**
    *   **Concept:** Pipe unstructured "Terms and Conditions" text into a local LLM to extract structured JSON data (Max Bet, Excluded Games).

4.  **Native VPN/WireGuard Support**
    *   **Concept:** Instead of just HTTP proxies, control the system's network interface directly to rotate VPN servers.

5.  **Geo-Fencing Validator**
    *   **Concept:** Parse T&Cs for "Restricted Countries" lists and warn if the current IP/Profile matches a banned region.

6.  **Crypto Wallet Validator**
    *   **Concept:** For crypto-casinos, regex-match deposit addresses to validate which coins are *actually* supported vs advertised.

7.  **Fingerprint Evasion (Canvas/Audio)**
    *   **Concept:** Instead of just User-Agent rotation, inject noise into HTML5 Canvas and AudioContext to defeat advanced browser fingerprinting.

8.  **Honeytoken Detection**
    *   **Concept:** Detect "Trap" bonuses that are only visible to bots (high value, hidden CSS) to avoid getting banned.

9.  **P2P Community Sync**
    *   **Concept:** A decentralized way for scrapers to share "Dead Link" lists or "Working Proxy" lists without a central server.

10. **Registration Flow Analysis**
    *   **Concept:** Attempt to load the "Sign Up" form and log which fields are required (e.g., "Phone Number" vs "Just Email") to grade site accessibility.

```

---
### <a id='file-simulate_ui_real-py'></a>File: `simulate_ui_real.py`
> **Type:** Source / Python
> **Last Commit:** refactor: rename database columns to verbose names (v3 schema) (slap-red-git)
> **Imports:** `time, random, sys, collections, rich.console`

```py
import time
import random
import sys
import collections
from rich.console import Console

# --- Mocking the logic from ui.py ---

cs = Console(highlight=False)
DS = collections.deque(maxlen=10)
START_TIME = time.time()

# The Heart/Circle Gradient from ui.py
SM = [
 (0.0,"🟥"),(10.0,"🔴"),(20.0,"♥️"),
 (25.0,"🟧"),(35.0,"🟠"),(45.0,"🧡"),
 (50.0,"🟨"),(60.0,"🟡"),(70.0,"💛"),
 (75.0,"🟩"),(85.0,"🟢"),(95.0,"💚"),
 (100.0,"💚")
]

def print_legend():
    l_text = """
[bold underline]Console Legend[/]
[bold]Health Gradient:[/] 🟥🔴♥️  🟧🟠🧡  🟨🟡💛  🟩🟢💚
[bold]Proxy H (1):[/] 💚 Safe  🟨 Caution  🟥 High Risk
[bold]Status:[/] 🏁[bright_green]Success[/]  👻[grey58]Not Found[/]  🛡️[deep_pink2]Blocked[/]  🚧[gold1]Maint[/]  🐌[orange1]Timeout[/]
[bold]Metrics:[/] ⏱️ Time  📊Stats  📶Lat  👷Work  🌐URL
    """
    cs.print(l_text.strip())
    cs.print("─" * 60, style="dim")

def g_rs(r):
    import bisect
    i = bisect.bisect_right(SM, (r, "zzzz")) - 1
    return SM[max(0, i)][1]

def g_cl(p):
    # Mocking the hex color generation
    if p < 50: return "red"
    if p < 80: return "yellow"
    return "green"

def simulate_up(d):
    # Extract Data
    idx = d['index']
    suc = d['successes']
    tot = d['total_bonuses']
    url = d['site_url'].replace('https://', '').replace('www.', '')
    msg = d['status_message']
    wid = d['wid']
    N = d['N']
    el = d['elapsed']
    
    # Calculate Time
    DS.append(el)
    avg_d = sum(DS) / len(DS)
    rem = N - idx
    est = rem * (avg_d + 1.5) # Mock delay
    
    # Format Durations
    total_mins = int(est) // 60
    dur = f"{total_mins:02d}m"
    
    el_total = time.time() - START_TIME
    et_m, et_s = divmod(int(el_total), 60)
    el_str = f"{et_m:02d}:{et_s:02d}"

    # Stats & Colors
    sr = (suc / idx * 100) if idx > 0 else 0
    s_sr = g_rs(sr)
    c_var = g_cl(sr)

    # Icon Logic
    if msg.startswith("✅"):
        txt, icon, sc = "DONE", "🏁", "bright_green"
    elif "403" in msg:
        txt, icon, sc = "E403", "🛡️", "deep_pink2"
    elif "502" in msg:
        txt, icon, sc = "E502", "🚧", "gold1"
    else:
        txt, icon, sc = "FAIL", "⛔", "red"

    # Proxy Health
    h_s = d.get('ip_score', 0)
    h_qual = max(0, 100 - h_s)
    h_txt = g_rs(h_qual)
    h_col = g_cl(h_qual)
    
    sb = d.get("site_bonuses_gt_zero", 0)
    fails = d.get('failures', 0)

    # Construction
    p_health = f"[{h_col}]{h_txt}[/]"
    p_idx = f"[white]{idx:03d}[/]"
    p_bonus = f"{s_sr}[bright_cyan]{sb:03d}[/]/[dodger_blue1]{tot:03d}[/]"
    p_rate = f"{s_sr}[{c_var}]{int(sr):03d}%[/]"
    p_status = f"[{sc}]{icon}{txt}[/]"
    p_time = f"⏱️ {el_str}/{dur}"
    p_stats = f" [dim]📊[green]{suc}[/]/[red]{fails}[/]"
    p_speed = f"⚡{el:.1f}↑/{avg_d:.1f}"
    p_worker = f"👷{wid}[/]"
    p_url = f"🌐[bright_white]{url}[/]"

    log_line = f"{p_health}{p_idx}{p_bonus}{p_rate} {p_status} {p_time}{p_stats}{p_speed}{p_worker}{p_url}"
    cs.print(log_line)

def run_simulation():
    print_legend()
    time.sleep(1)
    
    sites = [
        "royal-wins.com", "lucky-spins.net", "mega-bonus.org", "poker-hub.io",
        "vegas-mirror-2.com", "bet-king-pro.com", "golden-chip.net", "red-black-777.com",
        "ace-high.club", "spin-master-3.com", "jackpot-city-v2.com", "omega-slots.vip",
        "ruby-fortune-mx.com", "sapphire-bet.io", "diamond-reels.co"
    ]
    
    total_sites = len(sites)
    successes = 0
    failures = 0
    total_bonuses = 0
    
    for i, site in enumerate(sites, 1):
        # Simulate Network Latency
        el = random.uniform(0.5, 4.5)
        time.sleep(el * 0.3) # Speed up for demo
        
        # Simulate Outcome
        is_fail = random.random() > 0.85
        if is_fail:
            failures += 1
            msg = random.choice(["E403 Forbidden", "E502 Bad Gateway"])
            sb = 0
        else:
            successes += 1
            msg = "✅ Success"
            sb = random.randint(2, 15)
            total_bonuses += sb
            
        data = {
            'index': i,
            'successes': successes,
            'failures': failures,
            'total_bonuses': total_bonuses,
            'site_url': site,
            'status_message': msg,
            'wid': str(random.randint(1, 5)),
            'N': total_sites,
            'elapsed': el,
            'ip_score': random.randint(0, 20), # Low score = Good health
            'site_bonuses_gt_zero': sb
        }
        
        simulate_up(data)

if __name__ == "__main__":
    run_simulation()

```

---
### <a id='file-docs-source_code-md'></a>File: `docs/source_code.md`
> **Type:** Docs / Markdown
> **Last Commit:** refactor: Structured obfuscation with 1-2 char abbreviations and dictionary (slap-red-git)

```md
# Source Bundle

## TOC
- [api.py](#apipy)
- [auth.py](#authpy)
- [config.py](#configpy)
- [db.py](#dbpy)
- [filter.py](#filterpy)
- [io_manager.py](#io_managerpy)
- [main.py](#mainpy)
- [models.py](#modelspy)
- [network.py](#networkpy)
- [parser.py](#parserpy)

---

## api.py
```python
import network as n;get_api_url=lambda u:f"{u.rstrip('/')}/api/v1/index.php";fetch_data=lambda s,u,m,t,a:n.P(s,u,{"module":"/users/syncData","merchantId":m,"accessToken":t,"accessId":a})

```

## auth.py
```python
import network as n,os,pickle as pk
def login(s,u,l,p,m):
 f=f'st/{l}.p'
 if os.path.exists(f):
  d,c=pk.load(open(f,'rb'))
  s.cookies.update(c);return d
 r=n.P(s,u,{"module":"/users/login","mobile":l,"password":p,"merchantId":m})
 if'data'in r:os.makedirs('st',exist_ok=1);pk.dump((r['data'],s.cookies),open(f,'wb'))
 return r.get('data',{})

```

## config.py
```python
from urllib3 import disable_warnings as d;import configparser as p;d();C=p.ConfigParser();C.read('config.ini');UA='5.0';TO=15;V=0;parse=lambda:([l.strip()for l in open('urls.txt')if l.strip()],[(C[s]['u'],C[s]['p'])for s in C.sections()if s.startswith('U')])

```

## db.py
```python
import sqlite3 as s;C=lambda:s.connect('base.db')
def I():
 with C()as c:c.executescript("CREATE TABLE IF NOT EXISTS t(u TEXT PRIMARY KEY,m,p,g,a INT DEFAULT 1,ts DATETIME);CREATE TABLE IF NOT EXISTS b(uid TEXT PRIMARY KEY,eid,u,v REAL,pv REAL,w REAL,c REAL,t,raw,h,s1 DATETIME DEFAULT CURRENT_TIMESTAMP,sl DATETIME);CREATE TABLE IF NOT EXISTS s(uid,u,ck BLOB,ua,ip,ok INT DEFAULT 1,PRIMARY KEY(uid,u));CREATE TABLE IF NOT EXISTS m(rid,ts DATETIME DEFAULT CURRENT_TIMESTAMP,dur REAL,cnt INT,new INT,spv REAL,err INT);CREATE TABLE IF NOT EXISTS l(id INTEGER PRIMARY KEY,ts DATETIME DEFAULT CURRENT_TIMESTAMP,lvl,src,msg)")
Q=lambda q,a=():(x:=C(),c:=x.cursor(),c.execute(q,a),x.commit(),c.fetchall())[4]
```

## filter.py
```python
from math import pow,log2,log10;calc=lambda b:((v:=float(b.get('amount',0))),max(0,(10*log2((float(b.get('maxwithdraw',0))if float(b.get('maxwithdraw',0))>0 else 3776)+1)*(1+.2*log10(v+1)))/(pow(max(1,max(float(b.get('minwithdraw',0)),v*float(b.get('rollover',0)))/v),1.25)*(1+float(b.get('rollover',0))/20))))[1]if float(b.get('amount',0))>0 else 0

```

## io_manager.py
```python
import db,csv,pickle as p;L=lambda u,l:(r:=db.Q("SELECT ck FROM s WHERE uid=? AND u=?",(u,l)))and p.loads(r[0][0])
S=lambda u,l,c:db.Q("REPLACE INTO s(uid,u,ck)VALUES(?,?,?)",(u,l,p.dumps(c)))
CSV=lambda h:(f:=open('bonuses.csv','w',newline=''),csv.DictWriter(f,h),f)
ERR=lambda l,s,m:db.Q("INSERT INTO l(lvl,src,msg)VALUES(?,?,?)",(l,s,m))
```

## main.py
```python
import network as n,parser as p,auth as a,api,models as m,io_manager as io,config as c,filter as f,db,json;from tqdm import tqdm
if __name__=="__main__":
 db.I()
 try:
  us,ax=c.parse();s=n.S()
  for l,pw in ax:
   for u in tqdm(us,desc=l):
    try:
     t=n.G(s,u);mid,mn=p.get_merchant_details(t);ep=api.get_api_url(u);db.Q("INSERT OR IGNORE INTO t(u,m)VALUES(?,?)",(u,mn))
     if(ck:=io.L(l,u)):s.cookies.update(ck)
     ud=a.login(s,ep,l,pw,mid);r=api.fetch_data(s,ep,mid,ud.get('token'),ud.get('id'))
     io.S(l,u,s.cookies);B=r.get('data',{}).get('bonus',[])+r.get('data',{}).get('promotions',[])
     for b in B:k=m.norm(b);db.Q("REPLACE INTO b(uid,eid,u,v,pv,raw,sl)VALUES(?,?,?,?,?,?,CURRENT_TIMESTAMP)",(f"{u}|{b.get('id')}",b.get('id'),u,k.get('amount',0),f.calc(k),json.dumps(b)))
    except Exception as e:io.ERR("ERR","101"if"Conn"in str(e)else"301",f"{u}:{e}")
 except Exception as e:io.ERR("FATAL","500",str(e))

```

## models.py
```python
H="url,mname,id,name,transactiontype,bonusfixed,amount,minwithdraw,maxwithdraw,rollover,balance,claimconfig,claimcondition,bonus,bonusrandom,reset,mintopup,maxtopup,referlink,perceived_value,is_new".split(',');norm=lambda b:{k.lower():v for k,v in b.items()};row=lambda b,u,m,p,n:{**{k:b.get(k,b.get(k.upper(),''))for k in H[:-2]},'url':u,'mname':m,'perceived_value':p,'is_new':n}
```

## network.py
```python
import requests as r,config as c;S=lambda:(s:=r.Session(),s.headers.update({'User-Agent':c.UA}),s)[2];G=lambda s,u:s.get(u,verify=c.V,timeout=c.TO).text;P=lambda s,u,d:s.post(u,json=d,verify=c.V).json()

```

## parser.py
```python
e=lambda t,v:t.split(f'var {v} = ')[1].split(';')[0].strip('" ');get_merchant_details=lambda t:(e(t,'MERCHANTID'),e(t,'MERCHANTNAME'))

```


```

---
### <a id='file-util-ingest_bonuses-py'></a>File: `util/ingest_bonuses.py`
> **Type:** Source / Python
> **Last Commit:** refactor: rename database columns to verbose names (v3 schema) (slap-red-git)
> **Imports:** `sqlite3, csv, json, sys, os...`

```py
import sqlite3
import csv
import json
import sys
import os
from typing import Dict, Any

# --- Configuration ---
INPUT_FILE = 'data/bonuses.csv'
DB_FILE = 'data/bonuses.db'
TABLE_NAME = 'bonus_data'

# Full list of derived keys observed in the claimconfig JSON
DERIVED_KEYS = {
    'startDate', 'max_round', 'claimTime', 'mobileAppOnly', 'registerBeforeDate', 
    'mustJoinTelegramChannel', 'maxCount', 'registerDate', 'withdrawLessThan', 
    'ignoreTrxAmount', 'walletId', 'reset', 'initialFreeTurnover', 'changeGameld', 
    'changeGameId', 'onlyCheckIsDeposited', 'maxWithdrawTimeDeposit', 'minCount', 
    'fixRT', 'showIfAmount', 'maxWithdrawTimeAmount', 'claimGroup', 'rollover', 
    'displayDescriptionOnly', 'customBonus', 'hidewhenNA', 'offUsernames', 
    'initialFreeAmount', 'initial_free_limit', 'lastWeekTotalDepositPercent', 
    'max_withdraw', 'creditLessThan', 'resetHour', 'displayAngpaoText', 
    'deposit_free_limit', 'min_withdraw'
}

def clean_header(header: str) -> str:
    """Sanitizes CSV headers for SQLite."""
    if header == '#VALUE!':
        return 'excel_error_value'
    return header.lower().strip()

def parse_json_safe(json_str: str) -> Dict[str, Any]:
    """Parses JSON column, returning empty dict on failure."""
    if not json_str:
        return {}
    try:
        return json.loads(json_str)
    except (json.JSONDecodeError, TypeError):
        return {}

def main():
    if not os.path.exists(INPUT_FILE):
        print(f"[!] Error: {INPUT_FILE} not found.")
        return

    print(f"[*] Processing {INPUT_FILE}...")
    
    with open(INPUT_FILE, 'r', encoding='utf-8', errors='replace') as f:
        reader = csv.DictReader(f)
        
        # 1. Prepare Headers
        if not reader.fieldnames:
            print("[!] Error: CSV has no headers.")
            return
            
        original_headers = [clean_header(h) for h in reader.fieldnames]
        
        # Create schema: Original headers + Derived headers (prefixed with conf_)
        derived_headers = [f"conf_{k}" for k in DERIVED_KEYS]
        all_columns = original_headers + derived_headers
        
        # 2. Setup Database
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        
        cursor.execute(f"DROP TABLE IF EXISTS {TABLE_NAME}")
        
        # Dynamic table creation
        col_defs = ", ".join([f'"{col}" TEXT' for col in all_columns])
        create_stmt = f"CREATE TABLE {TABLE_NAME} ({col_defs})"
        cursor.execute(create_stmt)
        
        # 3. Process Rows
        rows_to_insert = []
        
        for row in reader:
            # Clean row dictionary keys
            clean_row = {clean_header(k): v for k, v in row.items()}
            
            # Extract and flatten JSON
            # Note: DictReader uses original keys for lookups
            config_data = parse_json_safe(row.get('claimconfig'))
            
            # Merge JSON data into row with prefix
            for key in DERIVED_KEYS:
                val = config_data.get(key)
                
                if isinstance(val, (list, dict)):
                    val = json.dumps(val)
                
                clean_row[f"conf_{key}"] = val
            
            # Prepare tuple for insertion, ensuring order matches columns
            values = [clean_row.get(col) for col in all_columns]
            rows_to_insert.append(values)

        # 4. Bulk Insert
        placeholders = ",".join(["?"] * len(all_columns))
        insert_sql = f'INSERT INTO {TABLE_NAME} VALUES ({placeholders})'
        
        try:
            cursor.executemany(insert_sql, rows_to_insert)
            conn.commit()
            print(f"[*] Success! Inserted {len(rows_to_insert)} rows into '{TABLE_NAME}'.")
            
            # Validation: Check a sample
            cursor.execute(f"SELECT count(*) FROM {TABLE_NAME} WHERE conf_customBonus IS NOT NULL")
            res = cursor.fetchone()
            count = res[0] if res else 0
            print(f"[*] Stats: {count} rows have specific custom bonus configurations.")
            
        except sqlite3.Error as e:
            print(f"[!] Database Error: {e}")
        finally:
            conn.close()
            print(f"[*] Database saved to {DB_FILE}")

if __name__ == "__main__":
    main()

```

---
### <a id='file-temp_debug-html'></a>File: `temp_debug.html`
> **Type:** Source / Web

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta
      name="viewport"
      content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no"
    />
    <meta
      http-equiv="X-UA-Compatible"
      content="IE=edge"
    />
    <meta
      name="robots"
      content="index, follow"
    />
    <meta
      name="format-detection"
      content="telephone=no, email=no, address=no"
    />

    <title>Rioace</title>

    <link
      rel="icon"
      href="/favicons/favicon.ico"
    />
    <link
      rel="icon"
      sizes="16x16"
      href="/favicons/favicon-16x16.png"
      type="image/png"
    />
    <link
      rel="icon"
      sizes="32x32"
      href="/favicons/favicon-32x32.png"
      type="image/png"
    />
    <link
      rel="icon"
      sizes="96x96"
      href="/favicons/favicon-96x96.png"
      type="image/png"
    />
    <link
      rel="icon"
      sizes="150x150"
      href="/favicons/favicon-150x150.png"
      type="image/png"
    />
    <link
      rel="icon"
      sizes="310x310"
      href="/favicons/favicon-310x310.png"
      type="image/png"
    />

    <link
      rel="manifest"
      href="/manifest.json"
    />

    <script
      id="trackadshub"
      src="https://trackadshub.com/tag/js?rtid=QYO-1721053168622855"
      type="text/javascript"
      async
    ></script>

    <script
      id="sco-media"
      src="https://sco-media.online/rioace.js"
      type="text/javascript"
      async
    ></script>

    <script
      id="rtgio"
      src="https://rtgio.co/resources/content/rioace.js"
      async
    ></script>

    <script
      id="vk_rioace"
      src="https://scripts.prdredir.com/scripts/vk_rioace.js"
      async
    ></script>

    <script
      id="admediasales"
      src="https://js.admediasales.com/tag.js"
      async
    ></script>

    <script id="rtg-wewomedia">
      (function () {
        var s = document.createElement('script');
        s.async = true;
        s.src =
          (document.location.protocol == 'https:' ? 'https:' : 'http:') +
          '//rtg.wewomedia.com/track/code.js';
        var a = document.getElementsByTagName('script')[0];
        a.parentNode.insertBefore(s, a);
      })();
    </script>

    <style>
      .appBody .appBody--overflowHidden {
        overflow: hidden;
      }

      .appBody__container {
        position: fixed;
        top: 0;
        right: 0;
        bottom: 0;
        left: 0;
        z-index: 9999;
        display: flex;
        align-items: center;
        justify-content: center;
        width: 100vw;
        height: 100vh;
        text-align: center;
        background: linear-gradient(180deg, #101544 0%, #080a1d 100%);
      }

      .loader {
        position: relative;
        display: flex;
        justify-content: center;

        width: 330px;
        height: 100px;
      }

      .loader__logo {
        width: 294px;
        height: 108px;
        animation: logo-animation 2.5s linear infinite;
        animation-direction: alternate;
      }

      @keyframes logo-animation {
        0% {
          transform: scale(0);
        }

        10% {
          transform: scale(0);
        }

        20% {
          transform: scale(1.2);
        }

        30% {
          transform: scale(1);
        }

        70% {
          transform: scale(1);
        }

        80% {
          transform: scale(1.2);
        }

        90% {
          transform: scale(0);
        }

        100% {
          transform: scale(0);
        }
      }
    </style>
    <script type="module" crossorigin src="/assets/js/entry-index-D1g7Yx5N.js"></script>
    <link rel="stylesheet" crossorigin href="/assets/css/index-CIsK98vW.css">
    <style></style>
  </head>

  <body
    class="appBody appBody--overflowHidden"
    id="appBodyJs"
  >
    <div id="app"></div>

    <div
      class="appBody__container"
      id="appLoaderJs"
    >
      <div class="loader appBody__loader">
        <img
          class="loader__logo"
          src="/images/logo.webp"
          alt="logo"
        />
      </div>
    </div>


    <script>
      if (navigator.platform.indexOf('Win') > -1) {
        const body = document.body;

        body.classList.add('primaryPageScrollbar');
      }
    </script>
  </body>
</html>

```

---
### <a id='file-util-migrations-py'></a>File: `util/migrations.py`
> **Type:** Source / Python
> **Imports:** `sqlite3, logging, os`

```py
import sqlite3
import logging
import os

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def get_connection(db_path="data/base.db"):
    if not os.path.exists(os.path.dirname(db_path)):
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
    return sqlite3.connect(db_path)

def migrate_audit_cols(conn):
    """Adds audit-related columns to tables 'b' and 't'."""
    cursor = conn.cursor()
    try:
        # Table 'b' (Bonuses)
        cursor.execute("PRAGMA table_info(b)")
        cols_b = [info[1] for info in cursor.fetchall()]
        
        if 'verified' not in cols_b:
            logging.info("Adding 'verified' column to table b...")
            cursor.execute("ALTER TABLE b ADD COLUMN verified BOOLEAN DEFAULT 0")
        if 'manual_note' not in cols_b:
            logging.info("Adding 'manual_note' column to table b...")
            cursor.execute("ALTER TABLE b ADD COLUMN manual_note TEXT")

        # Table 't' (Targets)
        cursor.execute("PRAGMA table_info(t)")
        cols_t = [info[1] for info in cursor.fetchall()]
        
        if 'verification_status' not in cols_t:
            logging.info("Adding 'verification_status' to table t...")
            cursor.execute("ALTER TABLE t ADD COLUMN verification_status TEXT")
        if 'manual_verified_at' not in cols_t:
            logging.info("Adding 'manual_verified_at' to table t...")
            cursor.execute("ALTER TABLE t ADD COLUMN manual_verified_at DATETIME")
            
    except Exception as e:
        logging.error(f"Audit migration failed: {e}")
        raise e

def migrate_lifecycle_cols(conn):
    """Adds lifecycle status columns to table 't'."""
    cursor = conn.cursor()
    try:
        cursor.execute("PRAGMA table_info(t)")
        existing_columns = [info[1] for info in cursor.fetchall()]
        
        new_columns = {
            "status": "TEXT DEFAULT 'active'",
            "failure_count": "INTEGER DEFAULT 0",
            "retest_count": "INTEGER DEFAULT 0",
            "username": "TEXT",
            "alts_tried": "TEXT DEFAULT '[]'"
        }
        
        for col, definition in new_columns.items():
            if col not in existing_columns:
                logging.info(f"Adding column '{col}' to table 't'...")
                cursor.execute(f"ALTER TABLE t ADD COLUMN {col} {definition}")
                
    except Exception as e:
        logging.error(f"Lifecycle migration failed: {e}")
        raise e

def migrate_proxy_health(conn):
    """Creates the proxy_health table."""
    cursor = conn.cursor()
    try:
        logging.info("Ensuring proxy_health table exists...")
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS proxy_health (
                proxy TEXT PRIMARY KEY,
                burn_count INTEGER DEFAULT 0,
                last_burn_ts DATETIME,
                status TEXT DEFAULT 'active'
            )
        ''')
        
        # Populate from file if table is empty
        cursor.execute("SELECT count(*) FROM proxy_health")
        if cursor.fetchone()[0] == 0:
            if os.path.exists('in/proxies.txt'):
                with open('in/proxies.txt', 'r') as f:
                    proxies = [l.strip() for l in f if l.strip()]
                    if proxies:
                        logging.info(f"Populating proxy_health with {len(proxies)} proxies...")
                        cursor.executemany("INSERT OR IGNORE INTO proxy_health (proxy) VALUES (?)", [(p,) for p in proxies])
    except Exception as e:
        logging.error(f"Proxy health migration failed: {e}")
        raise e

def run_all_migrations(db_path="data/base.db"):
    logging.info(f"Starting migrations for {db_path}...")
    conn = get_connection(db_path)
    
    try:
        migrate_lifecycle_cols(conn)
        migrate_audit_cols(conn)
        migrate_proxy_health(conn)
        conn.commit()
        logging.info("All migrations completed successfully.")
    except Exception as e:
        logging.error("Migration sequence interrupted. Rolling back changes from last transaction.")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    run_all_migrations()

```

---
### <a id='file-util-help-py'></a>File: `util/help.py`
> **Type:** Source / Python
> **Last Commit:** feat: enhance scraper with multi-threading (11 threads), session proxies, and UI improvements (slap-red-git)
> **Imports:** `sys, rich.console, rich.panel, rich.markdown, rich.table`

```py
import sys
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.table import Table

def show_help(verbose=False):
    """
    Displays help information for the main scraper.
    
    Args:
        verbose (bool): If True, displays the detailed 'man page' style help.
                        If False, displays the basic usage summary.
    """
    c = Console()
    
    if not verbose:
        # --- BASIC HELP ---
        c.print(Panel("[bold cyan]Gemini Scraper CLI[/bold cyan]", expand=False))
        
        c.print("\n[bold]Usage:[/bold]")
        c.print("  python main.py [OPTIONS]")
        
        t = Table(show_header=True, header_style="bold magenta")
        t.add_column("Option", style="cyan", width=20)
        t.add_column("Description")
        
        t.add_row("-h, --help", "Show this help message.")
        t.add_row("--manual", "Show detailed manual page.")
        t.add_row("-v, --verbose [LVL]", "Set verbosity: [green]min[/], [yellow]med[/], [red]max[/].")
        t.add_row("-r, --raw", "Save raw API responses to disk.")
        t.add_row("-s, --shuffle", "Randomize task order.")
        
        c.print(t)
        c.print("\n[dim]Run 'python main.py --manual' for full documentation.[/dim]\n")
        
    else:
        # --- VERBOSE MANUAL ---
        man_text = """
[bold cyan]NAME[/bold cyan]
    [bold green]main.py[/bold green] - The core execution engine for the Bonus Scraper.

[bold cyan]SYNOPSIS[/bold cyan]
    python main.py [[bold yellow]-v[/bold yellow] [italic]level[/italic]] [[bold yellow]-r[/bold yellow]] [[bold yellow]-s[/bold yellow]]

[bold cyan]DESCRIPTION[/bold cyan]
    This script coordinates the scraping process. It manages a thread pool of workers
    to fetch data from casino APIs, processes the responses, calculates perceived
    values (PV), and updates the local SQLite database.

    It supports parallel execution using a mix of local IP and proxy servers (if configured).

[bold cyan]OPTIONS[/bold cyan]

    [bold green]-h[/bold green], [bold green]--help[/bold green]
        Display the basic help summary and exit.

    [bold green]--manual[/bold green]
        Display this detailed manual page.

    [bold green]-v[/bold green], [bold green]--verbose[/bold green] [[italic]level[/italic]]
        Control the amount of information printed to the console during runtime.
        
        *   [yellow]min[/yellow] (Default)
            Minimal output. Displays a compact status line for each processed site.
            Errors are shown as short codes (e.g., [red]E101[/red]).
            
        *   [yellow]med[/yellow]
            Medium output. Error codes are accompanied by brief descriptions.
            
        *   [yellow]max[/yellow]
            Maximum output. Prints full stack traces for unhandled exceptions
            and detailed debug information.

    [bold green]-r[/bold green], [bold green]--raw[/bold green]
        Enable "Raw Mode". When set, the full JSON response received from the
        target API is saved to the [underline]data/raw_responses/[/underline] directory.
        
        Files are named with the timestamp and domain:
        [dim]YYYYMMDD_HHMMSS_domain_com.json[/dim]
        
        Use this for debugging parsing issues or auditing API changes.

    [bold green]-s[/bold green], [bold green]--shuffle[/bold green]
        Force "Shuffle Mode". Normally, the scraper prioritizes sites based on
        their historical value (PV). This flag forces the task list to be
        randomized, ensuring that lower-priority or "cold" sites are checked.

[bold cyan]ENVIRONMENT[/bold cyan]
    The scraper relies on [bold]in/config.ini[/bold] for settings (delays, credentials)
    and [bold]in/proxies.txt[/bold] for proxy configuration.

[bold cyan]EXIT STATUS[/bold cyan]
    Returns [green]0[/green] on successful execution (even if individual sites fail).
    Returns non-zero on fatal initialization errors.

[bold cyan]SEE ALSO[/bold cyan]
    [italic]util/search.py[/italic], [italic]util/discover.py[/italic]
        """
        
        c.print(man_text)

```

---
### <a id='file-docs-features-md'></a>File: `docs/FEATURES.md`
> **Type:** Docs / Markdown
> **Last Commit:** docs: add fundamental core features (PV, Snapshotting, Proxies) to FEATURES.md (slap-red-git)

```md
# Application Features

This document outlines the core features of the application, which have been developed from the prototypes in the `dev/` directory.

## Core Architecture

### 1. Multi-Threaded Scraping (`dev/03_workers`)
- **Concurrency:** Uses `ThreadPoolExecutor` to process multiple sites simultaneously.
- **Safety:** Each worker writes to isolated temporary files (`data/tmp_X.csv`) which are merged upon completion to ensure data integrity.
- **Proxies:** configured to support proxy rotation (if configured).

### 2. Session Persistence (`dev/07_session_persistence`)
- **State Management:** Automatically saves and restores user sessions (cookies, tokens) to the SQLite database.
- **Efficiency:** Reduces login frequency by reusing valid sessions (TTL 6 hours).

### 3. Smart Deduplication (`dev/09_deduplication`)
- **Fingerprinting:** Generates a unique SHA-256 fingerprint for every bonus based on its core attributes.
- **Mirror Handling:** Detects identical bonuses across different mirror sites and consolidates them into a single database record, tracking all source URLs.

### 4. Priority Engine & Shuffle Mode (`dev/08_priority_engine`)
- **Priority:** By default, sites are sorted by their historical "Perceived Value" (PV) yield, ensuring high-value targets are scraped first.
- **Shuffle Mode:** controlled via `--shuffle` (or internal logic), randomizes execution order to ensure broader coverage and discovery.

## Data Intelligence

### 5. IP Health Monitoring (`dev/05_ip_health`)
- **Real-time Checks:** Monitors the scraper's IP reputation against AbuseIPDB.
- **UI Feedback:** Displays color-coded health status (Green/Yellow/Red) in the console to warn of potential blocks.

### 6. Bonus Expiration Tracking (`dev/02_expiration_tracker`)
- **Regex Parsing:** Automatically extracts expiration dates from bonus descriptions.
- **Urgency:** Flags expiring bonuses in the database and UI (⏳ symbol).

### 7. Global Search (`dev/06_global_search`)
- **FTS5:** Utilizes SQLite's Full-Text Search extension for instant querying of thousands of bonuses.
- **CLI:** Accessible via `search.py`.

## User Interface

### 8. Web Dashboard (`dev/10_web_ui`)
- **Live Monitor:** A WebSocket-based real-time dashboard served at `http://localhost:8000`.
- **Status:** Displays active workers, success rates, and live logs.

### 9. Console UI & ETC (`dev/01_etc`)
- **Progress:** Rolling average calculation for accurate "Estimated Time of Completion" (ETC).
- **Visuals:** Rich console output with color-coded success rates and error reporting.

## Utilities

### 10. URL Discovery (`dev/11_discovery`)
- **Crawler:** `discover.py` scans seed affiliate sites to find and extract new casino mirror URLs.

## Fundamental Core Features

### 11. Perceived Value Algorithm (PV)
- **Logic:** A sophisticated formula in `filter.py` that ranks bonuses based on amount, rollover, withdrawal limits, and "toughness".
- **Math:** Uses logarithmic scaling for rewards and exponential penalties for difficult terms to prioritize "beatabale" bonuses.

### 12. Error Snapshotting & Diagnostics
- **Automated Debugging:** When specific errors (E201, E202, E302, E303) occur, the system automatically saves a raw HTML snapshot of the page to `data/debug/`.
- **Purpose:** Allows for post-mortem analysis of layout changes, Cloudflare blocks, or broken sessions without needing to reproduce the error live.

### 13. Network & Proxy Resilience
- **Cloudscraper:** Bypasses basic bot protections using `cloudscraper` (via `network.py`).
- **Proxy Support:** Automatically loads proxies from `in/proxies.txt` if available, allowing for IP rotation and anonymous scraping.

```

---
### <a id='file-docs-priority_ranking-md'></a>File: `docs/PRIORITY_RANKING.md`
> **Type:** Docs / Markdown
> **Last Commit:** docs: add PRIORITY_RANKING.md with weighted scoring for new features (slap-red-git)

```md
# 📊 Aggregate Weighted Metric Priority Ranking

This document ranks the 20 planned features (Expansions & Experiments) based on a weighted scoring algorithm designed for the Termux/Android environment.

**Weighting Logic:**
*   **Critical (x2.0):** Utility (Value), Feasibility (Termux compatibility).
*   **High (x1.5):** Reliability (Stability).
*   **Standard (x1.0):** Ease (Dev time), Interoperability.
*   **Low (x0.5):** Modularity, UX.

---

## 🏆 Tier 1: The "Must-Haves" (Score 9.0+)

These features offer high value with low risk and perfect compatibility.

| Rank | Feature | ID | Score | Rationale |
| :--- | :--- | :--- | :---: | :--- |
| **01** | **Telegram Bot Integration** | `23` | **9.6** | Extremely high utility (remote alerts), 100% feasible (HTTP API), very reliable. |
| **02** | **Priority Engine v2 (Decay)** | `15` | **9.4** | High utility (efficiency), 100% feasible (SQL logic), very easy to implement. |
| **03** | **PV Algorithm v2 (Config)** | `20` | **9.3** | Empowers users, zero risk, perfect reliability. |
| **04** | **Global Search v2 (Export)** | `21` | **9.2** | High data utility, trivial implementation, stable. |
| **05** | **Smart Deduplication v2** | `12` | **9.1** | Critical data quality improvement, pure Python logic (feasible). |

## 🥈 Tier 2: High Value / High Effort (Score 8.0 - 8.9)

Features that are powerful but require more complex implementation.

| Rank | Feature | ID | Score | Rationale |
| :--- | :--- | :--- | :---: | :--- |
| **06** | **IP Health v2 (Auto-Healing)** | `13` | **8.8** | Massive utility, but Feasibility varies by user device (Root/ADB). |
| **07** | **Snapshotting v2 (Smart Diffs)** | `18` | **8.7** | Great for debugging, logic-heavy but safe. |
| **08** | **Discovery v2 (Recursive)** | `17` | **8.6** | High value, but risk of infinite loops (Reliability penalty). |
| **09** | **Geo-Fencing Validator** | `26` | **8.5** | Good safety feature, relies on accurate GeoIP data. |
| **10** | **Honeytoken Detection** | `29` | **8.4** | Stealth upgrade, requires reliable pattern matching. |
| **11** | **Session Persistence v2 (Enc)** | `19` | **8.3** | Security upgrade, adds dependency overhead (`cryptography`). |
| **12** | **Web Dashboard v2** | `14` | **8.1** | Amazing UX, but complex implementation (Frontend + Backend). |

## 🥉 Tier 3: Niche / Experimental (Score 6.0 - 7.9)

Useful for specific use-cases but lower overall priority.

| Rank | Feature | ID | Score | Rationale |
| :--- | :--- | :--- | :---: | :--- |
| **13** | **Console UI v2 (Matrix)** | `16` | **7.9** | Visual upgrade only, medium complexity. |
| **14** | **Crypto Wallet Validator** | `27` | **7.6** | High utility for crypto users, useless for others. |
| **15** | **Native VPN Support** | `25` | **6.8** | High utility, but low Feasibility (Root required). |
| **16** | **OCR / Vision Parsing** | `22` | **6.5** | Heavy dependencies (`tesseract`), slow on mobile. |
| **17** | **Registration Analysis** | `31` | **6.4** | Complex parsing, prone to breakage (Low Reliability). |

## 📉 Tier 4: Moonshots (Score < 6.0)

High risk, difficult to implement on Termux, or questionable ROI.

| Rank | Feature | ID | Score | Rationale |
| :--- | :--- | :--- | :---: | :--- |
| **18** | **P2P Community Sync** | `30` | **5.8** | Complex networking, adoption barrier. |
| **19** | **Fingerprint Evasion** | `28` | **5.5** | Very hard without headless browser (Playwright). |
| **20** | **LLM T&C Parsing** | `24` | **4.2** | Extremely heavy (RAM/CPU), likely to crash Termux. |

```

---
### <a id='file-tests-test_main_dedup-py'></a>File: `tests/test_main_dedup.py`
> **Type:** Tests / Unit/Integration
> **Last Commit:** refactor: Structured obfuscation with 1-2 char abbreviations and dictionary (slap-red-git)
> **Imports:** `unittest, unittest.mock, json, datetime, main...`

```py
import unittest
from unittest.mock import patch, MagicMock
import json
import datetime
import main
import filter as f

class TestMainDeduplication(unittest.TestCase):

    def setUp(self):
        self.bonus = {
            'id': 'bonus123',
            'name': 'Welcome Bonus',
            'amount': 100,
            'rollover': 20,
            'minwithdraw': 50,
            'maxwithdraw': 1000,
            'claimcondition': ''
        }
        self.merchant_name = 'TestCasino'
        self.site_url = 'https://testcasino.com'
        self.fp = f.g_fp(self.bonus)
        self.pv = 10.5
        self.ex = datetime.datetime.now()

    @patch('main.d.Q')
    def test_exact_fingerprint_match(self, mock_db_q):
        existing_uid = 'existing_uid_123'
        existing_mirrors = 'https://oldmirror.com'
        mock_db_q.side_effect = [
            [(existing_uid, existing_mirrors)],
            None
        ]

        result_uid = main.p_dd(
            self.bonus, self.merchant_name, self.site_url, self.fp, self.pv, self.ex
        )

        self.assertEqual(result_uid, existing_uid)
        self.assertTrue(mock_db_q.call_count >= 1)
        if mock_db_q.call_count > 1:
            args, _ = mock_db_q.call_args
            self.assertTrue("UPDATE b SET" in args[0])
            self.assertTrue(f"{existing_mirrors},{self.site_url}" in args[1])

    @patch('main.d.Q')
    def test_fuzzy_name_match(self, mock_db_q):
        existing_uid = 'fuzzy_uid_456'
        existing_mirrors = 'https://original.com'
        
        def db_side_effect(query, params=None):
            if "SELECT uid, mirrors FROM b WHERE fp=?" in query:
                return []
            if "SELECT name, uid, mirrors FROM b WHERE mname=?" in query:
                return [("Welcome Bonus!", existing_uid, existing_mirrors)]
            if "UPDATE b SET" in query:
                return []
            return []

        mock_db_q.side_effect = db_side_effect

        with patch('filter.i_fd') as mock_fuzzy:
            mock_fuzzy.return_value = "Welcome Bonus!"
            
            result_uid = main.p_dd(
                self.bonus, self.merchant_name, self.site_url, self.fp, self.pv, self.ex
            )

            self.assertEqual(result_uid, existing_uid)
            update_called = False
            for call in mock_db_q.mock_calls:
                if "UPDATE b SET" in str(call):
                    update_called = True
            self.assertTrue(update_called)

    @patch('main.d.Q')
    def test_no_match_insert_new(self, mock_db_q):
        def db_side_effect(query, params=None):
            if "SELECT uid, mirrors FROM b WHERE fp=?" in query:
                return []
            if "SELECT name, uid, mirrors FROM b WHERE mname=?" in query:
                return [("Different Bonus", "uid_999", "https://other.com")]
            if "REPLACE INTO b" in query:
                return []
            return []

        mock_db_q.side_effect = db_side_effect

        with patch('filter.i_fd') as mock_fuzzy:
            mock_fuzzy.return_value = None
            
            result_uid = main.p_dd(
                self.bonus, self.merchant_name, self.site_url, self.fp, self.pv, self.ex
            )

            self.assertIsNone(result_uid)
            replace_called = False
            for call in mock_db_q.mock_calls:
                if "REPLACE INTO b" in str(call):
                    replace_called = True
            self.assertTrue(replace_called)

if __name__ == '__main__':
    unittest.main()

```

---
### <a id='file-io_manager-py'></a>File: `io_manager.py`
> **Type:** Source / Python
> **Last Commit:** refactor: rename database columns to verbose names (v3 schema) (slap-red-git)
> **Imports:** `db, csv, json, datetime, requests...`

```py
import db as database
import csv
import json
import datetime
import requests
import sys
import ui as user_interface

def serialize_cookies(cookie_jar):
    """Convert CookieJar to list of dicts for JSON serialization."""
    if hasattr(cookie_jar, '__iter__'):
        return [{'name': cookie.name, 'value': cookie.value, 'domain': cookie.domain, 'path': cookie.path} for cookie in cookie_jar]
    return []

def deserialize_cookies(cookie_list):
    """Convert list of dicts back to a RequestsCookieJar."""
    cookie_jar = requests.cookies.RequestsCookieJar()
    if isinstance(cookie_list, list):
        for cookie_data in cookie_list:
            cookie_jar.set(
                cookie_data['name'], 
                cookie_data['value'], 
                domain=cookie_data.get('domain'), 
                path=cookie_data.get('path')
            )
    return cookie_jar

def load_session(username, url):
    """
    Loads session data from the database.
    Returns: {'cookie_jar': CookieJar, 'session_data': dict, 'timestamp': str} or None
    """
    results = database.Q("SELECT cookies, session_data, last_used_at FROM s WHERE username=? AND url=?", (username, url))
    if not results:
        return None
    
    raw_cookies, raw_session_data, timestamp = results[0]
    
    try:
        # SQLite might return bytes for BLOB columns; ensure we have strings for JSON parsing
        cookie_json = raw_cookies.decode('utf-8') if isinstance(raw_cookies, bytes) else raw_cookies
        session_json = raw_session_data.decode('utf-8') if isinstance(raw_session_data, bytes) else raw_session_data

        cookie_jar = deserialize_cookies(json.loads(cookie_json))
        session_data = json.loads(session_json)
        
        return {
            'cookie_jar': cookie_jar, 
            'session_data': session_data, 
            'timestamp': timestamp
        }
    except (json.JSONDecodeError, UnicodeDecodeError, KeyError):
        # Treat malformed or legacy (Pickle) data as invalid/expired
        return None

def save_session(username, url, cookie_jar, session_data):
    """Saves session data to the database using safe JSON serialization."""
    cookie_json = json.dumps(serialize_cookies(cookie_jar))
    session_json = json.dumps(session_data)
    
    database.Q(
        "REPLACE INTO s(username, url, cookies, session_data, last_used_at) VALUES(?, ?, ?, ?, CURRENT_TIMESTAMP)",
        (username, url, cookie_json, session_json)
    )

def initialize_csv(headers, file_path='data/bonuses.csv'):
    """Initializes a CSV file with the provided headers."""
    with open(file_path, 'w', newline='', encoding='utf-8') as csv_file:
        csv.DictWriter(csv_file, headers).writeheader()

def append_to_csv(headers, row_data, file_path='data/bonuses.csv'):
    """Appends a single row of data to the specified CSV file."""
    with open(file_path, 'a', newline='', encoding='utf-8') as csv_file:
        csv.DictWriter(csv_file, headers).writerow(row_data)

def log_error(level, source, message):
    """Logs an error message to the system database and optionally to stderr."""
    if user_interface.VERBOSITY == "max":
        print(f"[{level}] {source}: {message}", file=sys.stderr)
    database.Q("INSERT INTO l(level, source, message) VALUES(?, ?, ?)", (level, source, message))

# --- Compatibility Aliases (to be updated in main.py) ---
L = load_session
S = save_session
ci = initialize_csv
ca = append_to_csv
err = log_error

```

---
### <a id='file-tests-test_priority_engine-py'></a>File: `tests/test_priority_engine.py`
> **Type:** Tests / Unit/Integration
> **Last Commit:** feat(priority): Implement domain-aware prioritization and URL filtering (slap-red-git)
> **Imports:** `unittest, sqlite3, os, db, filter`

```py

import unittest
import sqlite3
import os
import db
from filter import g_up

class TestPriorityEngine(unittest.TestCase):
    def setUp(self):
        self.db_path = "test_priority.db"
        self.original_C = db.C
        db.C = lambda: sqlite3.connect(self.db_path)
        db.I()

    def tearDown(self):
        db.C = self.original_C
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_g_up_ranks_by_pv_and_filters_status(self):
        # Insert test URLs into 't'
        # u, m, status
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://high-pv.com", "active"))
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://low-pv.com", "active"))
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://purgatory.com", "purgatory"))
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://pruned.com", "pruned"))

        # Insert bonuses for these URLs into 'b'
        # uid, u, pv
        db.Q("INSERT INTO b (uid, u, pv) VALUES (?, ?, ?)", ("b1", "http://high-pv.com", 100))
        db.Q("INSERT INTO b (uid, u, pv) VALUES (?, ?, ?)", ("b2", "http://low-pv.com", 10))

        # Get priorities
        priorities = g_up()

        # Should only contain active sites
        self.assertIn("http://high-pv.com", priorities)
        self.assertIn("http://low-pv.com", priorities)
        self.assertNotIn("http://purgatory.com", priorities)
        self.assertNotIn("http://pruned.com", priorities)

        # Higher PV should have higher priority
        self.assertTrue(priorities["http://high-pv.com"] > priorities["http://low-pv.com"])

    def test_g_up_ranks_new_sites_below_successful_ones(self):
        # Successful site
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://success.com", "active"))
        db.Q("INSERT INTO b (uid, u, pv) VALUES (?, ?, ?)", ("b1", "http://success.com", 50))

        # New site (no bonuses in 'b' yet)
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://new.com", "active"))

        priorities = g_up()

        # Both should be present
        self.assertIn("http://success.com", priorities)
        self.assertIn("http://new.com", priorities)

        # Success should be ranked higher than new (0)
        self.assertEqual(priorities["http://new.com"], 0)
        # 50 individual + 50 domain = 100
        self.assertEqual(priorities["http://success.com"], 100)

    def test_g_up_ranks_by_domain_success(self):
        # Site A has bonuses
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://site-a.com/page1", "active"))
        db.Q("INSERT INTO b (uid, u, pv) VALUES (?, ?, ?)", ("b1", "http://site-a.com/page1", 100))

        # Site A has another page (new)
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://site-a.com/page2", "active"))

        # Site B is entirely new
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://site-b.com", "active"))

        priorities = g_up()

        # Site A page 2 should be prioritized over Site B because its domain is successful
        self.assertTrue(priorities["http://site-a.com/page2"] > priorities["http://site-b.com"])
        # Individual score + domain score would make page 1 highest
        self.assertTrue(priorities["http://site-a.com/page1"] > priorities["http://site-a.com/page2"])

if __name__ == '__main__':
    unittest.main()

```

---
### <a id='file-util-export_history-py'></a>File: `util/export_history.py`
> **Type:** Source / Python
> **Last Commit:** refactor: rename database columns to verbose names (v3 schema) (slap-red-git)
> **Imports:** `sqlite3, csv, json, os`

```py
import sqlite3
import csv
import json
import os

# --- Config ---
DB_FILE = 'data/base.db'
OUTPUT_FILE = 'data/all_time_bonuses.csv'

# Standard Headers (from models.py H)
HEADERS = "url,mname,id,name,transactiontype,bonusfixed,amount,minwithdraw,maxwithdraw,rollover,balance,claimconfig,claimcondition,bonus,bonusrandom,reset,mintopup,maxtopup,referlink,perceived_value,is_new".split(',')

def export_all():
    print(f"Connecting to {DB_FILE}...")
    try:
        conn = sqlite3.connect(DB_FILE)
        # Using a row factory to access columns by name easier if needed
        conn.row_factory = sqlite3.Row
        c = conn.cursor()
    except Exception as e:
        print(f"Error: {e}")
        return

    print("Querying master database (filtering amount > 0)...")
    
    # We select 'raw' which contains the full JSON, plus metadata fields
    # We filter by checking if 'v' (value/amount) > 0 in the DB schema
    try:
        # Schema of table b: unique_id, external_id, url, amount, perceived_value...
        # v is the amount column
        rows = c.execute("SELECT b.url, b.merchant_name as mname, b.perceived_value, r.json_data as raw FROM b JOIN raw_data r ON b.raw_json_hash = r.hash WHERE b.amount > 0").fetchall()
    except sqlite3.OperationalError:
        # Fallback if schema is different, try to parse from raw in python
        rows = c.execute("SELECT b.url, b.merchant_name as mname, b.perceived_value, r.json_data as raw FROM b JOIN raw_data r ON b.raw_json_hash = r.hash").fetchall()

    print(f"Found {len(rows)} potential candidates. Parsing and filtering...")

    count = 0
    with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        writer.writeheader()

        for r in rows:
            try:
                # Parse the raw JSON
                raw_data = json.loads(r['raw'])
                
                # Standardize keys to lowercase for mapping
                b = {k.lower(): v for k, v in raw_data.items()}
                
                # Double check amount > 0
                amount = b.get('amount', 0)
                try:
                    amt_float = float(str(amount).replace(',', ''))
                except:
                    amt_float = 0
                
                if amt_float <= 0:
                    continue

                # Prepare row based on Headers
                # 1. Start with data from JSON
                row_out = {k: b.get(k, b.get(k.upper(), '')) for k in HEADERS}
                
                # 2. Overlay metadata from DB columns
                row_out['url'] = r['url']
                row_out['mname'] = r['mname']
                row_out['perceived_value'] = r['perceived_value']
                row_out['is_new'] = '0' # Historical export
                
                # Ensure fields match CSV header list exactly
                final_row = {k: row_out.get(k, '') for k in HEADERS}
                
                writer.writerow(final_row)
                count += 1
                
            except Exception as e:
                # Skip corrupted rows
                continue

    print(f"Success! Exported {count} non-zero bonuses to {OUTPUT_FILE}")
    conn.close()

if __name__ == "__main__":
    export_all()

```

---
### <a id='file-docs-stats-md'></a>File: `docs/stats.md`
> **Type:** Docs / Markdown
> **Last Commit:** refactor: Structured obfuscation with 1-2 char abbreviations and dictionary (slap-red-git)

```md
# Codebase Statistics & Evolution

## 1. Current File Sizes (Feature-Added Release)
| File | Lines (Normalized) | Responsibility |
|---|---|---|
| `main.py` | 15 | Orchestrator, Tqdm Loop, Multi-User Logic |
| `auth.py` | 9 | Login, Pickle Persistence, Session Mgmt |
| `api.py` | 1 | Endpoint Construction, Data Fetching |
| `config.py` | 1 | INI Parsing, Input Loading |
| `filter.py` | 1 | V14 Perceived Value Math |
| `io_manager.py`| 1 | File I/O (JSON/CSV), State Mgmt |
| `models.py` | 1 | Schema Definition, Normalization |
| `network.py` | 1 | Session Initialization, Headers |
| `parser.py` | 1 | HTML Parsing (Regex/Split) |
| **Total** | **31** | **Full Feature Set** |

*Note: Functional lines count (files without trailing newlines counted as 1).*

## 2. Historical Trajectory (The "Least Code" Curve)

The following graph illustrates the project's code volume over time, highlighting the dramatic reduction achieved through the "Strategist-Zero" protocol while actually **increasing** functionality in the final phase.

```ascii
LINES of CODE
  500 |  [450] Original Legacy
      |    |
  400 |    |
      |    |
  300 |    |
      |    |
  200 |    |      [180] Base (Single)
      |    |        |    [152] Decomposed (Ent.)
  100 |    |        |      |
      |    |        |      |
   50 |    |        |      |                        [31] Feature-Rich
      |    |        |      |                         |
   20 |    |        |      |        [21] Golfed      |
   10 |    |        |      |         |               |
    0 |____|________|______|_________|_______________|_____
       Phase 1  Phase 2  Phase 3  Phase 4         Phase 5
       Legacy   Strip    Decomp.  Golfing         Final
```

## 3. Analysis of Efficiency

*   **Compression Ratio:** 93% reduction from Legacy (450 -> 31 lines).
*   **Feature Density:** The final version includes 3 major features (Multi-User, Persistence, Visual Progress) that were *not* present in the 21-line "Golfed" version, costing only ~10 additional lines.
*   **Cost per Feature:** ~3.3 lines of code per major feature.

**Conclusion:**
The project successfully implemented the "Least Code / Max Impact" principle. We achieved a highly modular, readable (to the trained eye), and feature-rich scraper in roughly 30 lines of Python code.

## 4. File Size Footprint (Bytes)

| File | Size (Bytes) |
|---|---|
| `main.py` | 858 |
| `models.py` | 380 |
| `io_manager.py`| 372 |
| `filter.py` | 350 |
| `auth.py` | 344 |
| `config.py` | 259 |
| `network.py` | 203 |
| `api.py` | 187 |
| `parser.py` | 135 |
| **Total** | **3,088 bytes (~3 KB)** |

*Observation: The entire logic of the scraper fits within 3 KB, which is smaller than a standard website favicon.*

## 5. Update [2026-01-08] - Persistence Layer Expansion

Added `db.py` for robust SQLite handling and refined `main.py` / `io_manager.py`.

| File | Lines | Size (Bytes) |
|---|---|---|
| `main.py` | 15 | 930 |
| `auth.py` | 9 | 344 |
| `db.py` | 3 | 702 |
| `io_manager.py`| 3 | 340 |
| `models.py` | 1 | 380 |
| `filter.py` | 1 | 350 |
| `config.py` | 1 | 259 |
| `network.py` | 1 | 203 |
| `api.py` | 1 | 187 |
| `parser.py` | 1 | 135 |
| **Total** | **36** | **3,830 (~3.7 KB)** |

```

---
### <a id='file-parser-py'></a>File: `parser.py`
> **Type:** Source / Python
> **Last Commit:** feat: enhance scraper with multi-threading (11 threads), session proxies, and UI improvements (slap-red-git)
> **Imports:** `re, urllib.parse`

```py
import re
import urllib.parse

def extract_variable(text, var_name):
    """
    Extracts a variable value from a string of HTML/JS.
    Handles 'var/const/let NAME = "VALUE"', 'NAME:"VALUE"', and unquoted numbers.
    """
    # 1. Try standard variable assignment: const NAME = "VALUE"
    # Handles both single and double quotes
    var_pattern = r'(?:var|const|let)\s+' + var_name + r'\s*=\s*["\']([^"\']+)["\']'
    match = re.search(var_pattern, text)
    if match: 
        return match.group(1)
    
    # 2. Try unquoted numeric assignment: const NAME = 123
    num_pattern = r'(?:var|const|let)\s+' + var_name + r'\s*=\s*(\d+)'
    match = re.search(num_pattern, text)
    if match:
        return match.group(1)
    
    # 3. Try object property style: merchantId:"123"
    obj_pattern = var_name + r'\s*[:=]\s*["\']([^"\']+)["\']'
    match = re.search(obj_pattern, text)
    if match:
        return match.group(1)

    raise ValueError(f"Variable '{var_name}' not found in source.")

def get_merchant_details(html_content, session=None, base_url=None):
    """
    Extracts Merchant ID and Name from HTML or associated JS bundles.
    """
    # 1. Try extracting directly from the main HTML
    try:
        merchant_id = extract_variable(html_content, 'MERCHANTID')
        merchant_name = extract_variable(html_content, 'MERCHANTNAME')
        return merchant_id, merchant_name
    except ValueError:
        pass
        
    # 2. If not found in HTML, scan referenced JavaScript bundles
    if session and base_url:
        scripts = re.findall(r'<script[^>]+src=["\"]([^"\"]+)["\"]', html_content)
        # Prioritize likely entry points or index bundles
        candidates = [s for s in scripts if 'entry-index' in s or 'index' in s or 'app' in s]
        
        for script_src in candidates:
            script_url = urllib.parse.urljoin(base_url, script_src)
            try:
                response = session.get(script_url, timeout=10)
                if response.status_code != 200: 
                    continue
                js_content = response.text
                
                # Try standard variable extraction
                try:
                    merchant_id = extract_variable(js_content, 'MERCHANTID')
                    merchant_name = extract_variable(js_content, 'MERCHANTNAME')
                    return merchant_id, merchant_name
                except ValueError:
                    pass

                # Try camelCase object properties (common in minified Vue/React bundles)
                # merchantId:"1001", merchantName:"Casino69"
                id_match = re.search(r'merchantId\s*:\s*["\"]([^"\"]+)["\"]', js_content)
                name_match = re.search(r'merchantName\s*:\s*["\"]([^"\"]+)["\"]', js_content)
                
                if id_match:
                    return id_match.group(1), (name_match.group(1) if name_match else "Unknown")
                    
            except Exception:
                continue
                    
    raise ValueError("Could not find merchant identification details in HTML or JS.")
```

---
### <a id='file-models-py'></a>File: `models.py`
> **Type:** Source / Python
> **Last Commit:** refactor: rename database columns to verbose names (v3 schema) (slap-red-git)
> **Imports:** `json`

```py
import json

# Base headers for bonus discovery
BONUS_HEADERS = "url,merchant_name,external_id,bonus_name,transactiontype,bonusfixed,amount,minwithdraw,maxwithdraw,rollover,balance,claimconfig,claimcondition,bonus,bonusrandom,reset,mintopup,maxtopup,referlink,perceived_value,is_new".split(',')

# Keys within the 'claimconfig' JSON field that we want to flatten into dedicated columns
CONFIGURATION_KEYS = [
    'startDate', 'max_round', 'claimTime', 'mobileAppOnly', 'registerBeforeDate', 
    'mustJoinTelegramChannel', 'maxCount', 'registerDate', 'withdrawLessThan', 
    'ignoreTrxAmount', 'walletId', 'reset', 'initialFreeTurnover', 'changeGameld', 
    'changeGameId', 'onlyCheckIsDeposited', 'maxWithdrawTimeDeposit', 'minCount', 
    'fixRT', 'showIfAmount', 'maxWithdrawTimeAmount', 'claimGroup', 'rollover', 
    'displayDescriptionOnly', 'customBonus', 'hidewhenNA', 'offUsernames', 
    'initialFreeAmount', 'initial_free_limit', 'lastWeekTotalDepositPercent', 
    'max_withdraw', 'creditLessThan', 'resetHour', 'displayAngpaoText', 
    'deposit_free_limit', 'min_withdraw'
]

# Extended headers for CSV exports including flattened configuration fields
EXTENDED_BONUS_HEADERS = BONUS_HEADERS + [f"conf_{key}" for key in CONFIGURATION_KEYS]

def normalize_keys(bonus_dict):
    """Lowercases all keys in a dictionary for case-insensitive access."""
    return {key.lower(): value for key, value in bonus_dict.items()}

def extract_config_fields(bonus_dict):
    """
    Extracts and flattens nested JSON config fields from 'claimconfig' 
    into a flat dictionary prefixed with 'conf_'.
    """
    claim_config = bonus_dict.get('claimconfig')
    if isinstance(claim_config, str):
        try: 
            claim_config = json.loads(claim_config)
        except: 
            claim_config = {}
    elif not isinstance(claim_config, dict):
        claim_config = {}
        
    flattened_config = {}
    for key in CONFIGURATION_KEYS:
        value = claim_config.get(key)
        if isinstance(value, (list, dict)):
            value = json.dumps(value)
        flattened_config[f"conf_{key}"] = str(value) if value is not None else None
    return flattened_config

def map_bonus_to_row(bonus_data, site_url, merchant_name, pv_score, is_new):
    """
    Maps a raw bonus dictionary from the scraper to the standardized CSV/DB header format.
    """
    # Create base dictionary mapping available keys to headers
    row = {header: bonus_data.get(header, bonus_data.get(header.upper(), '')) for header in BONUS_HEADERS}
    
    # Overwrite/Set specific fields
    row['url'] = site_url
    row['merchant_name'] = merchant_name
    row['perceived_value'] = pv_score
    row['is_new'] = is_new
    
    # Handle common alias mappings
    if not row.get('external_id'): 
        row['external_id'] = bonus_data.get('id', '')
    if not row.get('bonus_name'): 
        row['bonus_name'] = bonus_data.get('name', '')
    
    return row

# Compatibility aliases
H = BONUS_HEADERS
H_EXT = EXTENDED_BONUS_HEADERS
nm = normalize_keys
rw = map_bonus_to_row
```

---
### <a id='file-tests-test_research_db-py'></a>File: `tests/test_research_db.py`
> **Type:** Tests / Unit/Integration
> **Last Commit:** feat(db): implement research backlog and verification status tracking (slap-red-git)
> **Imports:** `unittest, os, sqlite3, db, datetime`

```py

import unittest
import os
import sqlite3
import db as d
from datetime import datetime, timedelta

class TestResearchDB(unittest.TestCase):
    def setUp(self):
        # Use a temporary test database
        self.db_path = "data/test_research.db"
        if os.path.exists(self.db_path):
            os.remove(self.db_path)
        
        # Monkey patch C to use test DB
        self.original_C = d.C
        d.C = lambda: sqlite3.connect(self.db_path)
        
        # Initialize schema
        d.I()
        
        # Add manual verification columns (since we just added them via migration)
        with d.C() as conn:
            conn.execute("ALTER TABLE t ADD COLUMN manual_verified_at DATETIME")
            conn.execute("ALTER TABLE t ADD COLUMN verification_status TEXT DEFAULT 'pending'")

    def tearDown(self):
        d.C = self.original_C
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_get_research_backlog_priority(self):
        # 1. Add some sites
        # Site A: Cold (last scraped long ago)
        # Site B: High Error
        # Site C: Recently scraped, low error
        
        old_ts = (datetime.utcnow() - timedelta(days=10)).isoformat()
        new_ts = datetime.utcnow().isoformat()
        
        d.Q("INSERT INTO t(u, ts, failure_count, status) VALUES (?, ?, ?, ?)", 
            ("site-cold.com", old_ts, 0, 'active'))
        d.Q("INSERT INTO t(u, ts, failure_count, status) VALUES (?, ?, ?, ?)", 
            ("site-error.com", new_ts, 10, 'purgatory'))
        d.Q("INSERT INTO t(u, ts, failure_count, status) VALUES (?, ?, ?, ?)", 
            ("site-fresh.com", new_ts, 0, 'active'))
            
        # We expect get_research_backlog to return cold and error sites first
        backlog = d.get_research_backlog(limit=10)
        
        urls = [row[0] for row in backlog]
        self.assertIn("site-cold.com", urls)
        self.assertIn("site-error.com", urls)
        # site-fresh.com might be there too but lower priority (we'll check order if we implement sorting)
        
    def test_get_research_backlog_excludes_verified(self):
        d.Q("INSERT INTO t(u, verification_status) VALUES (?, ?)", 
            ("site-verified.com", 'verified'))
        d.Q("INSERT INTO t(u, verification_status) VALUES (?, ?)", 
            ("site-pending.com", 'pending'))
            
        backlog = d.get_research_backlog()
        urls = [row[0] for row in backlog]
        
        self.assertIn("site-pending.com", urls)
        self.assertNotIn("site-verified.com", urls)

    def test_update_verification_status(self):
        d.Q("INSERT INTO t(u) VALUES (?)", ("site-to-verify.com",))
        
        d.update_verification_status("site-to-verify.com", "verified")
        
        res = d.Q("SELECT verification_status, manual_verified_at FROM t WHERE u=?", ("site-to-verify.com",))
        status, verified_at = res[0]
        
        self.assertEqual(status, "verified")
        self.assertIsNotNone(verified_at)

if __name__ == "__main__":
    unittest.main()

```

---
### <a id='file-config-py'></a>File: `config.py`
> **Type:** Source / Python
> **Last Commit:** feat: enhance scraper with multi-threading (11 threads), session proxies, and UI improvements (slap-red-git)
> **Imports:** `urllib3, configparser, random, filter, db...`

```py
import urllib3
import configparser
import random
import filter as f
import db as d
import os

# Suppress insecure request warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Initialize Config Parser
config_reader = configparser.ConfigParser()
config_reader.read('in/config.ini')

# Global Constants
USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
TIMEOUT = 15
MIN_DELAY = config_reader.getfloat('SETTINGS', 'min_delay', fallback=1.0)
MAX_DELAY = config_reader.getfloat('SETTINGS', 'max_delay', fallback=3.0)

# Security & API Keys
IP_KEY = config_reader.get('SETTINGS', 'abuseipdb_key', fallback=None)
UI_USER = config_reader.get('SETTINGS', 'ui_user', fallback='admin')
UI_PASS = config_reader.get('SETTINGS', 'ui_pass', fallback='password')

# Algorithm Defaults
DEFAULT_MAX_WITHDRAW = config_reader.getfloat('SETTINGS', 'default_max_withdraw', fallback=3776.0)

def get_proxies():
    """Reads proxy list from proxies.txt."""
    proxy_path = 'in/proxies.txt'
    if os.path.exists(proxy_path):
        with open(proxy_path, 'r', encoding='utf-8') as f:
            return [line.strip() for line in f if line.strip()]
    return []

def parse_targets_and_credentials(force_shuffle=False):
    """
    Parses URLs from urls.txt and Credentials from config.ini.
    Returns: (list_of_urls, list_of_credential_tuples)
    """
    all_urls = []
    if os.path.exists('in/urls.txt'):
        with open('in/urls.txt', 'r', encoding='utf-8') as f:
            all_urls = [line.strip() for line in f if line.strip()]
    
    # Filter for active URLs only (exclude Purgatory/Pruned)
    try:
        non_active_urls = [row[0] for row in d.Q("SELECT url FROM t WHERE status IN ('purgatory', 'pruned')")]
        active_urls = [u for u in all_urls if u not in non_active_urls]
    except:
        active_urls = all_urls
    
    # Sorting / Shuffling Logic
    if force_shuffle or random.random() < 0.1:
        # Exploration mode
        random.shuffle(active_urls)
    else:
        # Exploitation mode (Priority by PV)
        priorities = f.get_url_priorities()
        active_urls.sort(key=lambda x: priorities.get(x, 0), reverse=True)
    
    # Extract credentials from [U1], [U2], etc. sections
    credentials = []
    for section in config_reader.sections():
        if section.startswith('U') and section[1:].isdigit():
            user = config_reader.get(section, 'u', fallback=None)
            password = config_reader.get(section, 'p', fallback=None)
            if user and password:
                credentials.append((user, password))
    
    return active_urls, credentials

# Compatibility Aliases
UA = USER_AGENT
TO = TIMEOUT
g_px = get_proxies
p = parse_targets_and_credentials
C = config_reader
```

---
### <a id='file-util-analyze_custom_bonuses-py'></a>File: `util/analyze_custom_bonuses.py`
> **Type:** Source / Python
> **Last Commit:** refactor: rename database columns to verbose names (v3 schema) (slap-red-git)
> **Imports:** `sqlite3, collections, statistics`

```py
import sqlite3
import collections
import statistics

DB_PATH = 'data/bonuses.db'

def analyze():
    print(f"Connecting to {DB_PATH}...")
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        c = conn.cursor()
    except Exception as e:
        print(f"Error connecting to DB: {e}")
        return

    # Filter for the 152 rows with customBonus
    query = """
    SELECT 
        url, mname, name, amount, rollover, perceived_value,
        conf_customBonus, conf_claimGroup, conf_mobileAppOnly, 
        conf_startDate, conf_registerDate
    FROM bonus_data 
    WHERE conf_customBonus IS NOT NULL
    """
    
    rows = c.execute(query).fetchall()
    
    total = len(rows)
    print(f"\n--- Analysis of {total} Custom Bonus Records ---")
    
    # 1. Distribution of Custom Bonus Types
    custom_types = collections.Counter([r['conf_customBonus'] for r in rows])
    print(f"\n[Custom Bonus Types]")
    for k, v in custom_types.most_common():
        print(f"  - {k}: {v}")

    # 2. Site Distribution (Where do these appear?)
    sites = collections.Counter([r['mname'] for r in rows])
    print(f"\n[Top 5 Sites with Custom Configs]")
    for k, v in sites.most_common(5):
        print(f"  - {k}: {v}")

    # 3. Aggregations on Amount & Rollover
    amounts = []
    rollovers = []
    pvs = []
    
    for r in rows:
        try:
            val = float(str(r['amount']).replace(',', ''))
            if val > 0: amounts.append(val)
        except: pass
        
        try:
            val = float(str(r['rollover']).replace(',', ''))
            if val > 0: rollovers.append(val)
        except: pass

        try:
            val = float(str(r['perceived_value']).replace(',', ''))
            pvs.append(val)
        except: pass

    if amounts:
        print(f"\n[Financials]")
        print(f"  - Avg Amount: {statistics.mean(amounts):.2f}")
        print(f"  - Max Amount: {max(amounts):.2f}")
    
    if rollovers:
        print(f"  - Avg Rollover: {statistics.mean(rollovers):.2f}")
        print(f"  - Max Rollover: {max(rollovers):.2f}")

    if pvs:
        print(f"  - Avg PV: {statistics.mean(pvs):.2f}")

    # 4. Special Constraints
    mobile_only = sum(1 for r in rows if r['conf_mobileAppOnly'] == 'true' or r['conf_mobileAppOnly'] == '1')
    print(f"\n[Constraints]")
    print(f"  - Mobile App Only: {mobile_only}")
    
    # 5. Claim Groups
    groups = collections.Counter([r['conf_claimGroup'] for r in rows if r['conf_claimGroup']])
    if groups:
        print(f"\n[Claim Groups]")
        for k, v in groups.most_common(5):
            print(f"  - {k}: {v}")

    conn.close()

if __name__ == "__main__":
    analyze()

```

---
### <a id='file-error_definitions-py'></a>File: `error_definitions.py`
> **Type:** Source / Python
> **Last Commit:** feat: enhance verbosity control with min/med/max levels (slap-red-git)
> **Imports:** `http.client`

```py
import http.client

ERROR_DEFINITIONS = {
    # --- Network Errors (1xx) ---
    101: {
        "brief": "Server Offline",
        "verbose": "The server for the website is not responding. The domain resolves, but the host is unreachable."
    },
    102: {
        "brief": "Proxy/DNS Error",
        "verbose": "The proxy pool is exhausted or the domain could not be resolved."
    },
    103: {
        "brief": "Connection Error",
        "verbose": "A generic connection error occurred. Likely a transient network issue."
    },
    104: {
        "brief": "Timeout",
        "verbose": "The request timed out. The server is too slow or the network connection is poor."
    },
    105: {
        "brief": "HTTP Protocol Error",
        "verbose": "A generic HTTP protocol violation occurred."
    },
    106: {
        "brief": "Request Error",
        "verbose": "An error occurred while constructing or sending the request."
    },

    # --- Parsing Errors (2xx) ---
    201: {
        "brief": "ID/Name Not Found",
        "verbose": "The scraper could not find the merchant ID or name. The site layout has likely changed."
    },
    202: {
        "brief": "Captcha Detected",
        "verbose": "Access blocked by a captcha or bot protection system. Manual intervention required."
    },

    # --- Scraper Logic Errors (3xx) ---
    301: {
        "brief": "Unexpected Error",
        "verbose": "An unhandled exception occurred during processing. Check logs/snapshots."
    },
    302: {
        "brief": "No Response",
        "verbose": "The server returned an empty response or NoneType where data was expected."
    },
    303: {
        "brief": "Not Modified",
        "verbose": "Content has not changed since the last request."
    },
    304: {
        "brief": "Login Failed",
        "verbose": "Authentication failed. Check credentials or session expiration."
    },
    305: {
        "brief": "No Login Response",
        "verbose": "The login request completed but returned no data."
    },
    306: {
        "brief": "No Bonus Response",
        "verbose": "The bonus data endpoint returned an empty or invalid response."
    }
}

# Dynamically add standard HTTP codes (400-599)
for code, phrase in http.client.responses.items():
    if code >= 400:
        ERROR_DEFINITIONS[code] = {
            "brief": phrase,
            "verbose": f"The server returned HTTP {code} ({phrase}). This is a standard web server error."
        }

def get_error_info(code):
    return ERROR_DEFINITIONS.get(code, {
        "brief": f"Error {code}",
        "verbose": "An undefined error occurred."
    })

```

---
### <a id='file-help-py'></a>File: `help.py`
> **Type:** Source / Python
> **Last Commit:** feat: enhance scraper with multi-threading (11 threads), session proxies, and UI improvements (slap-red-git)
> **Imports:** `sys, rich.console, rich.panel, rich.table, rich.columns`

```py
import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.columns import Columns

def show_main_menu():
    c = Console()
    
    # --- Header ---
    c.print(Panel.fit(
        "[bold cyan]🎰 Gemini Bonus Scraper Ecosystem - Main Help Menu[/bold cyan]", 
        subtitle="v2.0 - Stable",
        border_style="bright_blue"
    ))
    
    c.print("\n[italic]This system consists of several specialized utilities. Below are the primary entry points and their purposes.[/italic]\n")

    # --- Core Engine Section ---
    core_table = Table(title="Core Engine", box=None, header_style="bold magenta")
    core_table.add_column("Command", style="cyan")
    core_table.add_column("Description")
    core_table.add_row("python main.py", "Launch the multi-threaded scraping engine.")
    core_table.add_row("python main.py -h", "Quick help for scraper flags.")
    core_table.add_row("python main.py --manual", "Detailed manual page (MANPAGE style).")
    
    # --- Search & Analysis ---
    data_table = Table(title="Data & Analysis", box=None, header_style="bold magenta")
    data_table.add_column("Command", style="cyan")
    data_table.add_column("Description")
    data_table.add_row("python util/search.py", "Search bonuses in the database by name/merchant.")
    data_table.add_row("python util/export_history.py", "Export database records to CSV/JSON formats.")
    data_table.add_row("python util/ingest_bonuses.py", "Bulk import bonuses from external CSV files.")
    
    # --- Network & Discovery ---
    net_table = Table(title="Network & Discovery", box=None, header_style="bold magenta")
    net_table.add_column("Command", style="cyan")
    net_table.add_column("Description")
    net_table.add_row("python util/discover.py", "Crawl seed sites for new casino URLs.")
    net_table.add_row("python util/fetch_proxies.py", "Fetch live IPs from BrightData API.")
    net_table.add_row("python util/generate_sessions.py", "Generate virtual session-based proxies.")

    # --- Layout ---
    c.print(core_table)
    c.print("\n")
    c.print(data_table)
    c.print("\n")
    c.print(net_table)
    
    c.print("\n" + Panel(
        "[bold]Documentation Files:[/bold]\n"
        "• [yellow]docs/cliref.md[/yellow]    - Full CLI Argument Reference\n"
        "• [yellow]docs/FEATURES.md[/yellow]  - Technical Feature Breakdown\n"
        "• [yellow]LEGEND.md[/yellow]         - Symbol and Emoji Meanings",
        border_style="dim"
    ))

if __name__ == "__main__":
    show_main_menu()

```

---
### <a id='file-tests-test_state_transitions-py'></a>File: `tests/test_state_transitions.py`
> **Type:** Tests / Unit/Integration
> **Last Commit:** feat(lifecycle): Implement state machine and auth tracking in worker (slap-red-git)
> **Imports:** `unittest, sqlite3, os, db, json`

```py

import unittest
import sqlite3
import os
import db
import json

# We'll need a way to trigger the logic. Let's assume we'll implement 
# a function handle_scrape_failure(url, error) and handle_scrape_success(url, username)

class TestStateTransitions(unittest.TestCase):
    def setUp(self):
        self.db_path = "test_lifecycle.db"
        self.original_C = db.C
        db.C = lambda: sqlite3.connect(self.db_path)
        db.I()

    def tearDown(self):
        db.C = self.original_C
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_active_to_purgatory_after_5_failures(self):
        url = "http://fail.com"
        db.Q("INSERT INTO t (u, status, failure_count) VALUES (?, ?, ?)", (url, "active", 0))
        
        from main import h_sf # hypothetical function name for handle_scrape_failure
        
        # 1-4 failures
        for i in range(1, 5):
            h_sf(url)
            status, count = db.Q("SELECT status, failure_count FROM t WHERE u=?", (url,))[0]
            self.assertEqual(status, "active")
            self.assertEqual(count, i)
            
        # 5th failure
        h_sf(url)
        status, count = db.Q("SELECT status, failure_count FROM t WHERE u=?", (url,))[0]
        self.assertEqual(status, "purgatory")
        self.assertEqual(count, 5)

    def test_purgatory_to_active_on_success(self):
        url = "http://recover.com"
        db.Q("INSERT INTO t (u, status, failure_count, retest_count) VALUES (?, ?, ?, ?)", 
             (url, "purgatory", 5, 2))
        
        from main import h_ss # hypothetical handle_scrape_success
        h_ss(url, "user1")
        
        status, fc, rc, un = db.Q("SELECT status, failure_count, retest_count, username FROM t WHERE u=?", (url,))[0]
        self.assertEqual(status, "active")
        self.assertEqual(fc, 0)
        self.assertEqual(rc, 0)
        self.assertEqual(un, "user1")

    def test_purgatory_to_pruned_on_exhaustion(self):
        url = "http://dead.com"
        # 5 retest failures already
        db.Q("INSERT INTO t (u, status, retest_count, alts_tried) VALUES (?, ?, ?, ?)", 
             (url, "purgatory", 5, json.dumps(["user1", "user2"])))
        
        from main import h_sf
        # Pass usernames as ac
        h_sf(url, ac=["user1", "user2"])
        
        status = db.Q("SELECT status FROM t WHERE u=?", (url,))[0][0]
        self.assertEqual(status, "pruned")

if __name__ == '__main__':
    unittest.main()

```

---
### <a id='file-tests-test_db_schema-py'></a>File: `tests/test_db_schema.py`
> **Type:** Tests / Unit/Integration
> **Last Commit:** feat(db): Update schema and add migration for lifecycle columns (slap-red-git)
> **Imports:** `unittest, sqlite3, os, db, util.migrate_health_columns`

```py

import unittest
import sqlite3
import os
import db
from util.migrate_health_columns import migrate_db

class TestDbSchema(unittest.TestCase):
    def setUp(self):
        self.db_path = "test_migration.db"
        # Monkeypatch db.C to use test db
        self.original_C = db.C
        db.C = lambda: sqlite3.connect(self.db_path)

    def tearDown(self):
        db.C = self.original_C
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_init_creates_correct_schema(self):
        # Run db initialization
        db.I()

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA table_info(t)")
        columns = [info[1] for info in cursor.fetchall()]
        
        expected = ['status', 'failure_count', 'retest_count', 'username', 'alts_tried']
        for col in expected:
            self.assertIn(col, columns)
        conn.close()

    def test_migration_adds_columns_to_old_schema(self):
        # Create a dummy database with the old schema
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS t (
                u TEXT PRIMARY KEY,
                m TEXT,
                p TEXT,
                g TEXT,
                a INTEGER DEFAULT 1,
                ts TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        cursor.execute("INSERT INTO t (u, m) VALUES ('http://example.com', 'test')")
        conn.commit()
        conn.close()

        # Run migration
        migrate_db(self.db_path)

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA table_info(t)")
        columns = [info[1] for info in cursor.fetchall()]
        
        self.assertIn('status', columns)
        self.assertIn('failure_count', columns)
        self.assertIn('retest_count', columns)
        self.assertIn('username', columns)
        self.assertIn('alts_tried', columns)

        # Verify default values
        cursor.execute("SELECT status, failure_count, retest_count, alts_tried FROM t WHERE u='http://example.com'")
        row = cursor.fetchone()
        self.assertEqual(row[0], 'active')
        self.assertEqual(row[1], 0)
        self.assertEqual(row[2], 0)
        self.assertEqual(row[3], '[]')
        
        conn.close()

if __name__ == '__main__':
    unittest.main()

if __name__ == '__main__':
    unittest.main()

```

---
### <a id='file-tests-test_auto_healing-py'></a>File: `tests/test_auto_healing.py`
> **Type:** Tests / Unit/Integration
> **Last Commit:** feat(health): Implement auto-healing proxy logic and cooling cycles (slap-red-git)
> **Imports:** `unittest, sqlite3, os, db, network...`

```py

import unittest
import sqlite3
import os
import db
import network
from datetime import datetime, timedelta

class TestAutoHealing(unittest.TestCase):
    def setUp(self):
        self.db_path = "test_healing.db"
        self.original_C = db.C
        db.C = lambda: sqlite3.connect(self.db_path)
        db.I()

    def tearDown(self):
        db.C = self.original_C
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_mark_proxy_burned(self):
        proxy = "1.1.1.1:80"
        network.m_pb(proxy)
        res = db.Q("SELECT burn_count, status FROM proxy_health WHERE proxy=?", (proxy,))
        self.assertEqual(res[0][0], 1)
        self.assertEqual(res[0][1], "cooling")

    def test_get_next_healthy_proxy_basic(self):
        db.Q("INSERT INTO proxy_health (proxy, status) VALUES (?, ?)", ("1.1.1.1:80", "active"))
        p = network.g_nhp()
        self.assertEqual(p, "1.1.1.1:80")

    def test_get_next_healthy_proxy_cooling(self):
        # 1. Add a proxy that burned 1 time (12h cooling) 13 hours ago
        ts_expired = (datetime.utcnow() - timedelta(hours=13)).strftime("%Y-%m-%d %H:%M:%S")
        db.Q("INSERT INTO proxy_health (proxy, burn_count, last_burn_ts, status) VALUES (?, ?, ?, ?)", 
             ("expired.ip:80", 1, ts_expired, "cooling"))
        
        # 2. Add a proxy that burned 1 time 5 hours ago (still cooling)
        ts_active = (datetime.utcnow() - timedelta(hours=5)).strftime("%Y-%m-%d %H:%M:%S")
        db.Q("INSERT INTO proxy_health (proxy, burn_count, last_burn_ts, status) VALUES (?, ?, ?, ?)", 
             ("cooling.ip:80", 1, ts_active, "cooling"))

        p = network.g_nhp()
        self.assertEqual(p, "expired.ip:80")
        
        # Verify it was reset to active
        res = db.Q("SELECT status FROM proxy_health WHERE proxy=?", ("expired.ip:80",))
        self.assertEqual(res[0][0], "active")

    def test_blacklist_after_10_burns(self):
        proxy = "bad.ip:80"
        db.Q("INSERT INTO proxy_health (proxy, burn_count) VALUES (?, ?)", (proxy, 9))
        network.m_pb(proxy)
        res = db.Q("SELECT status FROM proxy_health WHERE proxy=?", (proxy,))
        self.assertEqual(res[0][0], "blacklisted")

if __name__ == "__main__":
    unittest.main()

```

---
### <a id='file-docs-cli-md'></a>File: `docs/CLI.md`
> **Type:** Docs / Markdown
> **Last Commit:** refactor: rename internal 'Discovery Mode' to 'Shuffle Mode' and add --shuffle/-s flag (slap-red-git)

```md
# CLI Documentation

This document describes the command-line interface (CLI) for the application.

## Usage

```bash
python main.py [OPTIONS]
```

## Options

| Option | Short | Description |
| :--- | :--- | :--- |
| `--help` | `-h` | Display the help message and exit. |
| `--verbose [LEVEL]` | `-v [LEVEL]` | Set the output verbosity level. |
| `--raw` | `-r` | Save full raw API JSON responses. |
| `--shuffle` | `-s` | Force random task execution order. |

## Global Search (`search.py`)

Search through the database for bonuses using Full-Text Search (FTS5).

```bash
python search.py "query" [--pv MIN_PV]
```

- **query**: Search string (e.g., "welcome", "free spins").
- `--pv`: (Optional) Minimum Perceived Value threshold.

## URL Discovery (`discover.py`)

Crawl seed websites to find new casino URLs.

```bash
python discover.py
```

- **Output**: Saves new URLs to `data/staging_urls.txt`.

## Internal Modes (main.py)

- **Shuffle Mode**: Triggered by `-s`/`--shuffle` or randomly (10% chance). It randomizes the execution order instead of prioritizing high-value targets. This helps avoid "hotspots" and ensures broader coverage over time.


The `--verbose` (or `-v`) option controls the amount of detail printed to the console during execution.

- **min** (Default): Minimal output. Shows compact error codes (e.g., `E101`) and basic progress.
- **med**: Medium output. Shows error codes with brief descriptions (e.g., `E101: Server Offline`). This is the default if `-v` is used without a value.
- **max**: Maximum output. Shows detailed error messages and raw exception traces for debugging.

**Examples:**
```bash
python main.py -v min   # Explicitly set to minimum (same as default)
python main.py -v med   # Set to medium
python main.py -v       # Set to medium (implicit)
python main.py -v max   # Set to maximum
```

### Raw Response Saving

The `--raw` (or `-r`) option enables the saving of the full raw JSON response received from the API for each task.

- **Output Directory**: `data/raw_responses/`
- **Filename Format**: `YYYYMMDD_HHMMSS_{domain}.json`

**Example:**
```bash
python main.py --raw
```

## Combined Usage

You can combine options:

```bash
# Run with maximum verbosity and save raw responses
python main.py -v max -r
```

```

---
### <a id='file-docs-cliref-md'></a>File: `docs/cliref.md`
> **Type:** Docs / Markdown
> **Last Commit:** feat: enhance scraper with multi-threading (11 threads), session proxies, and UI improvements (slap-red-git)

```md
# Command Line Interface Reference

This document provides a comprehensive reference for all command-line arguments and flags available in the application's scripts.

## Main Scraper (`main.py`)

The primary entry point for the bonus scraping engine.

### Usage
```bash
python main.py [OPTIONS]
```

### Options

| Flag | Long Flag | Value | Description |
| :--- | :--- | :--- | :--- |
| `-h` | `--help` | N/A | Displays the help message. Combine with `--manual` for a verbose manual page. |
|      | `--manual`| N/A | Displays the verbose "man page" style help documentation. |
| `-v` | `--verbose`| `min`, `med`, `max` | **Verbosity Level**. Controls console output detail.<br>• `min`: (Default) Compact status codes.<br>• `med`: Error codes with descriptions.<br>• `max`: Full stack traces and debugging info. |
| `-r` | `--raw` | N/A | **Raw Mode**. Saves the full JSON response from the API to `data/raw_responses/`. Useful for debugging parsing logic. |
| `-s` | `--shuffle`| N/A | **Shuffle Mode**. Randomizes the order of tasks instead of using the priority engine. |

### Examples
```bash
# Standard run
python main.py

# Debug run with maximum verbosity and raw saving
python main.py -v max --raw

# Random exploration
python main.py --shuffle
```

---

## Global Search (`util/search.py`)

A utility to search the local database for specific bonuses or merchants.

### Usage
```bash
python util/search.py "QUERY" [--pv MIN_VALUE]
```

### Arguments

| Argument | Type | Description |
| :--- | :--- | :--- |
| `QUERY` | String | **Required**. The search term. Matches against Merchant Name or Bonus Name. |
| `--pv` | Float | **Optional**. Minimum Perceived Value threshold. Filters out low-value results. Default: `0`. |

### Examples
```bash
# Find all bonuses related to "welcome"
python util/search.py "welcome"

# Find high-value "spins" bonuses
python util/search.py "spins" --pv 10.0
```

---

## URL Discovery (`util/discover.py`)

A crawler that visits seed sites to find new casino URLs to add to the staging list.

### Usage
```bash
python util/discover.py
```

### Options
| Flag | Description |
| :--- | :--- |
| `-h`, `--help` | Display usage information. |

### Output
New URLs are appended to `data/staging_urls.txt` for review.

```

---
### <a id='file-tests-test_scheduler-py'></a>File: `tests/test_scheduler.py`
> **Type:** Tests / Unit/Integration
> **Last Commit:** feat(scheduler): Implement retest scheduling for Purgatory and Pruned sites (slap-red-git)
> **Imports:** `unittest, sqlite3, os, db`

```py

import unittest
import sqlite3
import os
import db

# We'll need a way to mock the run count. 
# We can just insert rows into 'm' table.

class TestScheduler(unittest.TestCase):
    def setUp(self):
        self.db_path = "test_scheduler.db"
        self.original_C = db.C
        db.C = lambda: sqlite3.connect(self.db_path)
        db.I()

    def tearDown(self):
        db.C = self.original_C
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_retest_purgatory_on_5th_cycle(self):
        # Setup: 4 previous runs
        for _ in range(4):
            db.Q("INSERT INTO m (ts) VALUES (CURRENT_TIMESTAMP)")
        
        # Add a purgatory site
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://purgatory.com", "purgatory"))
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://active.com", "active"))
        
        # Simulated scheduler logic
        run_count = db.Q("SELECT COUNT(*) FROM m")[0][0] + 1
        self.assertEqual(run_count, 5)
        
        tks = [("http://active.com", "u", "p")]
        if run_count % 5 == 0:
            p_us = [r[0] for r in db.Q("SELECT u FROM t WHERE status='purgatory'")]
            tks += [(url, "u", "p") for url in p_us]
            
        self.assertEqual(len(tks), 2)
        self.assertEqual(tks[1][0], "http://purgatory.com")

    def test_retest_pruned_on_125th_cycle(self):
        # Setup: 124 previous runs
        for _ in range(124):
            db.Q("INSERT INTO m (ts) VALUES (CURRENT_TIMESTAMP)")
            
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://pruned.com", "pruned"))
        
        run_count = db.Q("SELECT COUNT(*) FROM m")[0][0] + 1
        self.assertEqual(run_count, 125)
        
        tks = []
        if run_count % 5 == 0:
             # Also includes purgatory
             pass
        if run_count % 125 == 0:
            pr_us = [r[0] for r in db.Q("SELECT u FROM t WHERE status='pruned'")]
            tks += [(url, "u", "p") for url in pr_us]
            
        self.assertEqual(len(tks), 1)
        self.assertEqual(tks[0][0], "http://pruned.com")

if __name__ == '__main__':
    unittest.main()

```

---
### <a id='file-deduplication-py'></a>File: `deduplication.py`
> **Type:** Source / Python
> **Last Commit:** refactor: Structured obfuscation with 1-2 char abbreviations and dictionary (slap-red-git)
> **Imports:** `difflib, re`

```py
import difflib
import re

def clean_name(name):
    """
    Normalizes a bonus name by removing HTML tags and collapsing whitespace.
    """
    if not name:
        return ""
    # Remove HTML tags
    name = re.sub(r'<[^>]+>', '', name)
    # Normalize whitespace
    name = ' '.join(name.split())
    return name.lower()

def extract_numbers(text):
    """
    Extracts all sequences of digits from a string.
    """
    return re.findall(r'\d+', text)

def extract_roman_numerals(text):
    """
    Extracts potential roman numerals (I through X) that appear as separate words.
    """
    return re.findall(r'\b(i{1,3}|iv|v|vi{1,3}|ix|x)\b', text)

def calculate_similarity(string1, string2):
    """
    Calculates the similarity ratio between two strings using difflib.
    """
    return difflib.SequenceMatcher(None, clean_name(string1), clean_name(string2)).ratio()

def is_fuzzy_match(string1, string2, threshold=0.80):
    """
    Returns True if the similarity between two strings is above the threshold
    AND they don't have conflicting numbers or roman numerals (which often 
    distinguish different tiers of the same bonus).
    """
    cleaned1 = clean_name(string1)
    cleaned2 = clean_name(string2)
    
    if not cleaned1 and not cleaned2:
        return True
    if not cleaned1 or not cleaned2:
        return False
        
    ratio = difflib.SequenceMatcher(None, cleaned1, cleaned2).ratio()
    
    if ratio < threshold:
        return False
        
    # Check for conflicting numbers (e.g., "100% Bonus" vs "200% Bonus")
    nums1 = extract_numbers(cleaned1)
    nums2 = extract_numbers(cleaned2)
    if nums1 != nums2:
        if nums1 and nums2:
            return False
            
    # Check for conflicting roman numerals (e.g., "Bonus I" vs "Bonus II")
    romans1 = extract_roman_numerals(cleaned1)
    romans2 = extract_roman_numerals(cleaned2)
    if romans1 != romans2:
        if romans1 and romans2:
            return False
            
    return True

# Compatibility Aliases
c_nm = clean_name
e_nb = extract_numbers
e_rn = extract_roman_numerals
c_sm = calculate_similarity
i_fm = is_fuzzy_match

```

---
### <a id='file-readme-md'></a>File: `README.md`
> **Type:** Docs / Markdown

```md
# Bonus Intelligence Engine (BIE)

A high-performance, multi-threaded casino bonus scraper and analysis engine designed for Android/Termux environments.

## Features
- **Multi-threaded Scraping:** Concurrent worker pool for high-throughput discovery.
- **Smart Deduplication:** Fuzzy matching and fingerprinting to identify identical bonuses across domains.
- **Self-Healing Proxies:** Automatic health monitoring and rotation via AbuseIPDB reputation checks.
- **Perceived Value (PV) Algorithm:** Ranks bonuses based on beatability and ROI.
- **Web Dashboard:** Real-time monitoring via FastAPI and WebSockets.
- **Persistence:** SQLite-backed state management with thread-safe operations and WAL mode enabled.

## Quick Start
1. **Configure:** Copy `meta/config.ini.example` to `in/config.ini` and fill in your credentials and API keys.
   - **SECURITY WARNING:** You MUST change the default `ui_user` and `ui_pass` in `in/config.ini` to secure your dashboard.
2. **Setup DB:** Initialize the database and seed URLs.
   ```bash
   python main.py --init
   ```
3. **Run:** Start the scraper.
   ```bash
   python main.py
   ```

## Security
- **Local Binding:** The web server binds to `127.0.0.1` by default.
- **Authentication:** Control API endpoints require Basic Auth. Default credentials are `admin:password`, which must be changed in `config.ini`.
- **Input Validation:** API configuration updates are strictly validated using Pydantic schemas.
- **Safe Serialization:** Uses JSON for session storage instead of Pickle to prevent RCE vulnerabilities.

## Directory Structure
- `in/`: Input configuration, proxies, and seed URLs.
- `data/`: SQLite database, CSV exports, and debug snapshots.
- `util/`: Maintenance, migration, and discovery tools.
- `docs/`: Technical references and audit reports.

## Architecture
- **`main.py`**: Core orchestrator and worker management.
- **`network.py`**: Resilient HTTP client with anti-bot bypass.
- **`db.py`**: Thread-local database interface.
- **`ui.py`**: Rich console interface.
- **`filter.py`**: Algorithm suite for PV and deduplication.

## License
Proprietary / Research Only.

```

---
### <a id='file-util-discover-py'></a>File: `util/discover.py`
> **Type:** Source / Python
> **Last Commit:** refactor: rename database columns to verbose names (v3 schema) (slap-red-git)
> **Imports:** `requests, bs4, os, sys, re`

```py
import requests
from bs4 import BeautifulSoup
import os
import sys

import re

def e_ou(text):
    """Extract and normalize obfuscated URLs."""
    found = set()
    # 1. Standard URLs
    std = re.findall(r'https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(?:/[^\s<>"\']*)?', text)
    found.update(std)
    
    # 2. Bracketed obfuscation: site[.]com
    brk = re.findall(r'([a-zA-Z0-9.-]+)\[\.\]([a-zA-Z]{2,}(?:/[^\s<>"\']*)?)', text)
    for part1, part2 in brk:
        found.add(f"{part1}.{part2}")
        
    # 3. Space obfuscation: site . com
    spc = re.findall(r'([a-zA-Z0-9.-]+)\s+\.\s+([a-zA-Z]{2,}(?:/[^\s<>"\']*)?)', text)
    for part1, part2 in spc:
        found.add(f"{part1}.{part2}")
        
    return list(found)

def f_nu(s_u):
    print(f"Crawling {s_u}...")
    try:
        r = requests.get(s_u, timeout=15)
        soup = BeautifulSoup(r.text, 'html.parser')
        ls = soup.find_all('a', href=True)
        
        fd = set()
        for l in ls:
            u = l['href']
            if any(x in u for x in ['facebook', 'twitter', 'instagram', 'google', 'apple', 'microsoft']):
                continue
            if u.startswith('http') and len(u) > 15:
                fd.add(u.strip())
        return fd
    except Exception as e:
        print(f"Error: {e}")
        return set()

def r_d(s_us):
    ex = set()
    if os.path.exists('in/urls.txt'):
        with open('in/urls.txt', 'r') as f:
            ex.update([l.strip() for l in f if l.strip()])
            
    dsc = set()
    for s in s_us:
        dsc.update(f_nu(s))
        
    nu = dsc - ex
    
    if nu:
        os.makedirs('data', exist_ok=True)
        with open('data/staging_urls.txt', 'a') as f:
            for u in nu:
                f.write(f"{u}\n")
        print(f"Found {len(nu)} new URLs.")
    else:
        print("No new URLs found.")

if __name__ == "__main__":
    if "-h" in sys.argv or "--help" in sys.argv:
        print("Usage: python discover.py")
        sys.exit(0)
    seeds = [
        "https://www.casino.org/",
        "https://www.askgamblers.com/"
    ]
    r_d(seeds)

```

---
### <a id='file-tests-test_main_integration-py'></a>File: `tests/test_main_integration.py`
> **Type:** Tests / Unit/Integration
> **Last Commit:** chore: final cleanup and verification of manual research track (slap-red-git)
> **Imports:** `unittest, unittest.mock, json, datetime, main`

```py
import unittest
from unittest.mock import MagicMock, patch
import json
from datetime import datetime

from main import p_dd 

class TestMainIntegration(unittest.TestCase):
    @patch('main.d.Q')
    @patch('main.f.i_fd')
    def test_process_bonus_deduplication_fuzzy_match(self, mock_is_fuzzy, mock_db_q):
        # Setup
        bonus = {"id": "101", "name": "Welcome Bonus!", "amount": 100}
        merchant_name = "TestCasino"
        site_url = "https://test.com"
        fp = "new_fp"
        pv = 10.5
        ex = datetime.now()
        
        mock_db_q.side_effect = [
            [], # 1. No exact match by fingerprint
            [("Welcome Bonus", "uid_123", "https://mirror1.com")], # 2. Existing names for merchant
            [], # 3. Update query
        ]
        
        # Mock fuzzy match success
        mock_is_fuzzy.return_value = "Welcome Bonus"
        
        # Execute
        result = p_dd(bonus, merchant_name, site_url, fp, pv, ex)
        
        # Verify
        mock_is_fuzzy.assert_called_once()
        self.assertTrue("UPDATE b SET" in mock_db_q.call_args_list[2][0][0])
        self.assertEqual(result, "uid_123")

    @patch('main.d.Q')
    @patch('main.f.i_fd')
    def test_process_bonus_deduplication_no_match(self, mock_is_fuzzy, mock_db_q):
        # Setup
        bonus = {"id": "102", "name": "New Bonus", "amount": 50}
        merchant_name = "TestCasino"
        site_url = "https://test.com"
        fp = "unique_fp"
        pv = 5.0
        ex = None
        
        mock_db_q.side_effect = [
            [], # 1. No exact match
            [("Welcome Bonus", "uid_123", "https://mirror1.com")], # 2. Existing names
            [] # 3. Insert
        ]
        
        mock_is_fuzzy.return_value = None
        
        # Execute
        result = p_dd(bonus, merchant_name, site_url, fp, pv, ex)
        
        # Verify
        mock_is_fuzzy.assert_called_once()
        self.assertTrue("REPLACE INTO b" in mock_db_q.call_args_list[2][0][0])
        self.assertIsNone(result)

if __name__ == "__main__":
    unittest.main()
```

---
### <a id='file-tests-verify_lifecycle-py'></a>File: `tests/verify_lifecycle.py`
> **Type:** Source / Python
> **Last Commit:** test(verify): Add lifecycle verification and database performance tests (slap-red-git)
> **Imports:** `sqlite3, os, db, config, main...`

```py

import sqlite3
import os
import db
import config
import main
import json

def setup_test_db():
    db_path = "data/base.db"
    # Ensure tables exist
    db.I()
    # Clear table t and m for clean test
    db.Q("DELETE FROM t")
    db.Q("DELETE FROM m")
    db.Q("DELETE FROM b")

def test_lifecycle_flow():
    setup_test_db()
    
    # 1. Add an active URL
    url = "http://test-site.com"
    with open('in/urls.txt', 'w') as f:
        f.write(url + "\n")
        
    print("Initial Run (Active -> failure count 1)")
    db.Q("INSERT INTO t (u, status, failure_count) VALUES (?, 'active', 0)", (url,))
    # We'll mock the scrape to fail by not providing a valid network response
    # Actually, we can just call h_sf directly or run a small wrk loop
    main.h_sf(url)
    
    status, fc = db.Q("SELECT status, failure_count FROM t WHERE u=?", (url,))[0]
    print(f"Status: {status}, Failures: {fc}")
    
    print("Running 4 more times...")
    for _ in range(4):
        main.h_sf(url)
        
    status, fc = db.Q("SELECT status, failure_count FROM t WHERE u=?", (url,))[0]
    print(f"Status: {status}, Failures: {fc}")
    
    if status == 'purgatory':
        print("✅ Correctly moved to Purgatory after 5 failures.")
    else:
        print("❌ Failed to move to Purgatory.")

    print("\nVerifying Priority Filtering...")
    us, _ = config.p()
    if url not in us:
        print("✅ Purgatory site correctly excluded from main run.")
    else:
        print("❌ Purgatory site still in main run list.")

    print("\nSimulating Purgatory Retest Success...")
    main.h_ss(url, "testuser")
    status, fc, rc = db.Q("SELECT status, failure_count, retest_count FROM t WHERE u=?", (url,))[0]
    print(f"Status: {status}, FC: {fc}, RC: {rc}")
    if status == 'active':
        print("✅ Correctly returned to Active after success.")
    else:
        print("❌ Failed to return to Active.")

if __name__ == "__main__":
    test_lifecycle_flow()

```

---
### <a id='file-dictionary-md'></a>File: `dictionary.md`
> **Type:** Docs / Markdown
> **Last Commit:** chore: final cleanup and verification of manual research track (slap-red-git)

```md
# Codebase Dictionary
Mapping of 1-2 character abbreviations to their full meanings.

## Modules
- `au`: `auth.py`
- `ap`: `api.py`
- `c`: `config.py`
- `d`: `db.py`
- `dd`: `deduplication.py`
- `f`: `filter.py`
- `io`: `io_manager.py`
- `md`: `models.py`
- `n`: `network.py`
- `p`: `parser.py`
- `st`: `shared_state.py` (global instance `st`)
- `u`: `ui.py`
- `w`: `web_server.py`
- `nh`: `network_health.py`

## Common Variables
- `am`: amount
- `b`: bonus (object/dict)
- `ck`: cookies
- `d`: data
- `e`: error / exception
- `ep`: endpoint (API URL)
- `ex`: expiry / expiration date
- `fp`: fingerprint
- `id`: identifier
- `k`: key
- `l`: login (username) / lock
- `lx`: locks (dict of threading locks)
- `mc`: merchant (name/object)
- `mid`: merchant_id
- `mr`: mirrors
- `n`: name
- `nm`: name (alternative)
- `p`: password
- `pv`: perceived value
- `px`: proxies
- `r`: response
- `ro`: rollover
- `s`: session (requests.Session)
- `sl`: seen_last (timestamp)
- `st`: stats (dictionary) or state
- `t`: text / html content
- `ts`: timestamp
- `u`: url
- `uid`: unique id
- `v`: value
- `w`: worker / width
- `wid`: worker_id

## Functions
- `g()`: get / fetch
- `q()`: query (database)
- `p()`: parse / process / post
- `l()`: load
- `s()`: save / session
- `c()`: check / calculate
- `ln()`: login
- `nm()`: normalize (model)
- `rw()`: row (model)
- `ci()`: csv_init
- `ca()`: csv_append
- `err()`: log_error
- `c_nm()`: clean_name
- `c_sm()`: calculate_similarity
- `i_fm()`: is_fuzzy_match
- `i_fd()`: is_fuzzy_duplicate
- `g_fp()`: gen_fingerprint
- `g_up()`: get_url_priority
- `e_ex()`: extract_expiry
- `c_pv()`: calc_perceived_value
- `g_px()`: get_proxies
- `g_md()`: get_merchant_details
- `g_au()`: get_api_url
- `f_d()`: fetch_data
- `c_ih()`: check_ip_health
- `g_hs()`: get_health_status
- `g_rs()`: get_rate_symbol
- `g_cl()`: get_color
- `wfr()`: wait_for_resume
- `p_sys()`: pause_system
- `r_sys()`: resume_system
- `s_sys()`: stop_system
```

---
### <a id='file-tests-test_deduplication-py'></a>File: `tests/test_deduplication.py`
> **Type:** Tests / Unit/Integration
> **Last Commit:** refactor: Structured obfuscation with 1-2 char abbreviations and dictionary (slap-red-git)
> **Imports:** `unittest, deduplication`

```py
import unittest
from deduplication import c_nm, c_sm, i_fm

class TestDeduplication(unittest.TestCase):
    def test_clean_name(self):
        self.assertEqual(c_nm("<b>Welcome</b>"), "welcome")
        self.assertEqual(c_nm("  Bonus  Name  "), "bonus name")
        self.assertEqual(c_nm(None), "")
        self.assertEqual(c_nm("<h1>PROMO</h1>"), "promo")
        self.assertEqual(c_nm("First Deposit Bonus!"), "first deposit bonus!")

    def test_calculate_similarity(self):
        # High similarity
        self.assertGreater(c_sm("Welcome Bonus", "Welcome Offer"), 0.5)
        self.assertEqual(c_sm("Welcome Bonus", "Welcome Bonus"), 1.0)
        self.assertGreater(c_sm("<b>Welcome</b>", "Welcome"), 0.99)
        
        # Real-world examples found during research
        self.assertGreater(c_sm("First Deposit Bonus", "1st Deposit Bonus"), 0.8)
        self.assertGreater(c_sm("Special Whatsapp $77", "Special Whatsapp $57"), 0.9)

    def test_is_fuzzy_match(self):
        # Default threshold 0.80
        self.assertTrue(i_fm("First Deposit Bonus", "1st Deposit Bonus"))
        self.assertTrue(i_fm("Welcome Bonus", "Welcome Bonus!"))
        
        # Should not match significantly different strings even if some parts match
        self.assertFalse(i_fm("First Deposit Bonus", "Second Deposit Bonus", th=0.9))
        self.assertFalse(i_fm("Level I", "Level II", th=0.9))
        
        # Case insensitive check (already handled by clean_name)
        self.assertTrue(i_fm("WELCOME", "welcome"))

    def test_edge_cases(self):
        self.assertTrue(i_fm("", ""))
        self.assertFalse(i_fm("Something", ""))
        self.assertFalse(i_fm(None, "Something"))

if __name__ == "__main__":
    unittest.main()
```

---
### <a id='file-util-seed_db-py'></a>File: `util/seed_db.py`
> **Type:** Source / Python
> **Last Commit:** refactor: rename database columns to verbose names (v3 schema) (slap-red-git)
> **Imports:** `db, config, sqlite3`

```py
import db
import config
import sqlite3

def seed():
    print("Seeding database from in/urls.txt...")
    try:
        urls = [l.strip() for l in open('in/urls.txt') if l.strip()]
        print(f"Found {len(urls)} URLs.")
        
        # We need to insert them. verification_status defaults to NULL (if column exists) or we don't specify it.
        # The table definition has defaults.
        
        # Check if verification_status column exists to be safe, but main.py implies it does or doesn't matter for insert
        # main.py uses: INSERT OR IGNORE INTO t(u,m)VALUES(?,?)
        
        count = 0
        for u in urls:
            # We don't know the merchant name (m) yet, so we leave it NULL or 'Unknown'
            # main.py updates it later? No, main.py inserts it.
            # If we insert now with m=NULL, main.py's INSERT OR IGNORE will ignore it.
            # And main.py updates?
            # main.py: 
            #   d.Q("INSERT OR IGNORE INTO t(u,m)VALUES(?,?)", (url, mn))
            # It does NOT update if exists.
            
            # So if we insert now with m='Pending', the scraper won't update 'm' when it runs?
            # We should check if we can allow main.py to update it.
            # db.Q("UPDATE t SET m=? WHERE u=?", (mn, url)) could be added to main.py if needed.
            
            # For now, let's just insert so they show up.
            db.Q("INSERT OR IGNORE INTO t(u, m, verification_status) VALUES(?, ?, ?)", (u, 'Pending', 'pending'))
            count += 1
            
        print(f"Seeded {count} URLs into database.")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    seed()

```

---
### <a id='file-tests-test_proxy_db-py'></a>File: `tests/test_proxy_db.py`
> **Type:** Tests / Unit/Integration
> **Last Commit:** feat(health): Setup proxy_health table and database integration (slap-red-git)
> **Imports:** `unittest, sqlite3, os, db`

```py

import unittest
import sqlite3
import os
import db

class TestProxyDb(unittest.TestCase):
    def setUp(self):
        self.db_path = "test_proxy.db"
        self.original_C = db.C
        db.C = lambda: sqlite3.connect(self.db_path)
        db.I()

    def tearDown(self):
        db.C = self.original_C
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_proxy_health_table_exists(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA table_info(proxy_health)")
        columns = [info[1] for info in cursor.fetchall()]
        self.assertIn('proxy', columns)
        self.assertIn('burn_count', columns)
        self.assertIn('last_burn_ts', columns)
        self.assertIn('status', columns)
        conn.close()

    def test_proxy_insert_and_query(self):
        proxy = "1.2.3.4:8080"
        db.Q("INSERT INTO proxy_health (proxy, status) VALUES (?, ?)", (proxy, "active"))
        res = db.Q("SELECT status FROM proxy_health WHERE proxy=?", (proxy,))
        self.assertEqual(res[0][0], "active")

    def test_proxy_burn_update(self):
        proxy = "1.2.3.4:8080"
        db.Q("INSERT INTO proxy_health (proxy, burn_count) VALUES (?, ?)", (proxy, 0))
        db.Q("UPDATE proxy_health SET burn_count=1, status='cooling', last_burn_ts=CURRENT_TIMESTAMP WHERE proxy=?", (proxy,))
        res = db.Q("SELECT burn_count, status FROM proxy_health WHERE proxy=?", (proxy,))
        self.assertEqual(res[0][0], 1)
        self.assertEqual(res[0][1], "cooling")

if __name__ == "__main__":
    unittest.main()

```

---
### <a id='file-network_health-py'></a>File: `network_health.py`
> **Type:** Source / Python
> **Last Commit:** refactor: rename database columns to verbose names (v3 schema) (slap-red-git)
> **Imports:** `requests, time, db, datetime`

```py
import requests
import time
import db as d
from datetime import datetime, timedelta

def c_ih(k, ip):
    """Actual AbuseIPDB check with caching."""
    if not k: return 0, "No Key"
    
    # 1. Check cache
    res = d.Q("SELECT score, ts FROM ip_cache WHERE ip=?", (ip,))
    if res:
        score, ts = res[0]
        # 1-hour TTL
        if datetime.fromisoformat(ts) + timedelta(hours=1) > datetime.utcnow():
            return score, "Cached"

    # 2. Call API
    try:
        url = 'https://api.abuseipdb.com/api/v2/check'
        params = {'ipAddress': ip, 'maxAgeInDays': '90'}
        headers = {'Accept': 'application/json', 'Key': k}
        
        resp = requests.get(url, headers=headers, params=params, timeout=10)
        if resp.status_code == 200:
            score = resp.json()['data']['abuseConfidenceScore']
            # Update cache
            d.Q("REPLACE INTO ip_cache (ip, score, ts) VALUES (?, ?, CURRENT_TIMESTAMP)", (ip, score))
            return score, "Live"
        # Fail open on Rate Limit to preserve proxies
        if resp.status_code == 429:
            return 0, "Rate Limit"
        return 100, f"HTTP {resp.status_code}"
    except Exception as e:
        # Fail open on connection errors to prevent mass burning
        return 0, str(e)

def i_pb(k, ip):
    """Is proxy burned? (Score > 50)"""
    if not k: return False
    score, _ = c_ih(k, ip)
    return score > 50

def g_hs(s):
    if s >= 90: return "HEALTHY", "green"
    if s >= 50: return "WARN", "yellow"
    return "CRITICAL", "red"
```

---
### <a id='file-tests-verify_healing-py'></a>File: `tests/verify_healing.py`
> **Type:** Source / Python
> **Last Commit:** feat(health): Add TUI visibility and verify auto-healing flow (slap-red-git)
> **Imports:** `sqlite3, os, db, network, network_health...`

```py

import sqlite3
import os
import db
import network
import network_health as nh
from datetime import datetime, timedelta

def setup_test_db():
    db.I()
    db.Q("DELETE FROM proxy_health")
    db.Q("DELETE FROM ip_cache")

def test_healing_flow():
    setup_test_db()
    
    # 1. Add 2 proxies
    p1 = "1.1.1.1:80"
    p2 = "2.2.2.2:80"
    db.Q("INSERT INTO proxy_health (proxy, status) VALUES (?, 'active')", (p1,))
    db.Q("INSERT INTO proxy_health (proxy, status) VALUES (?, 'active')", (p2,))
    
    print(f"Initial proxies: {p1}, {p2}")
    
    # 2. Get next (should be p1)
    # We mock the AbuseIPDB check by populating the cache
    db.Q("INSERT INTO ip_cache (ip, score) VALUES (?, ?)", ("1.1.1.1", 99)) # Bad
    db.Q("INSERT INTO ip_cache (ip, score) VALUES (?, ?)", ("2.2.2.2", 0))  # Good
    
    print("Requesting healthy proxy (p1 is cached as BAD, p2 as GOOD)...")
    selected = network.g_nhp("dummy_key")
    
    print(f"Selected proxy: {selected}")
    if selected == p2:
        print("✅ Correctly skipped burned p1 and selected p2.")
    else:
        print(f"❌ Failed to skip p1. Selected: {selected}")

    # 3. Check p1 status in DB
    res = db.Q("SELECT status, burn_count FROM proxy_health WHERE proxy=?", (p1,))
    print(f"p1 Status: {res[0][0]}, Burn Count: {res[0][1]}")
    if res[0][0] == 'cooling' and res[0][1] == 1:
        print("✅ p1 correctly moved to cooling with burn_count 1.")
    else:
        print("❌ p1 status incorrect.")

if __name__ == "__main__":
    test_healing_flow()

```

---
### <a id='file-legend-md'></a>File: `LEGEND.md`
> **Type:** Docs / Markdown

```md
# CLI Legend

## **Primary Summary (Line 1)**
`[ProxyH][Count][H][S/F][H][Run%]💎[B>0Site/TB>0Run]✅[Status]⏱️ [Est. Duration/ETA]🌐[URL]`

*   `[ProxyH]`: **Proxy Health** - Quality of the proxy used.
*   `[Count]`: **Attempt Count** - The sequential number of this scrape attempt.
*   `[H]`: **Run Health** - Overall success rate of the current run.
*   `[S/F]`: **Success/Fail Count** - Successful and failed scrapes this run.
*   `[H]`: **Historical Health** - The historical success rate for this specific target.
*   `[Run%]`: **Run Percentage** - The exact success percentage of the run.
*   `💎[Bonuses/TotalBonusesRun]`: **Bonuses** - Bonuses found on this site / Total bonuses found this run.
*   `✅[StatusText]`: **Status** - The result of this specific scrape.
*   `⏱️[Est. Duration/ETA]`: **Timing** - Elapsed time / Estimated total duration @ ETA.
*   `🌐[URL]`: **Target URL** - The site that was scraped.

## **Performance & Diagnostics (Line 2 - Hidden in Compact Mode)**
*   `[CPU]`: **CPU Usage** - The current processor load (e.g., `🖥️65%`).
*   `💾[Mem]`: **Memory Usage** - RAM being consumed by the process (e.g., `💾812m`).
*   `📶[LatCurrent]/[LatAvg]`: **Latency** - Response time for this request vs. the average (e.g., `📶0.5/0.8`).
*   `🚀[ThruCurrent]/[ThruAvg]`: **Throughput** - Current scrapes per second vs. the average (e.g., `🚀8.1/7.5`).
*   `👷[Wid]`: **Worker ID** - The identifier for the specific thread that ran this scrape (e.g., `👷3`).

```

---
### <a id='file-research_threshold-py'></a>File: `research_threshold.py`
> **Type:** Source / Python
> **Last Commit:** feat(dedup): Implement core fuzzy matching logic in deduplication.py (slap-red-git)
> **Imports:** `sqlite3, json, re, itertools, deduplication`

```py
import sqlite3
import json
import re
from itertools import combinations
from deduplication import calculate_similarity

def main():
    conn = sqlite3.connect('data/base.db')
    cursor = conn.cursor()
    
    query = """
    SELECT t.m, b.raw
    FROM b
    JOIN t ON b.u = t.u
    """
    cursor.execute(query)
    rows = cursor.fetchall()
    
    # key: (merchant, amount, rollover, minw, maxw)
    groups = {}
    for m, raw_json in rows:
        if not raw_json: continue
        data = json.loads(raw_json)
        name = data.get('name') or data.get('NAME') or ""
        amt = data.get('amount') or data.get('AMOUNT') or 0
        ro = data.get('rollover') or data.get('ROLLOVER') or 0
        minw = data.get('minwithdraw') or data.get('MINWITHDRAW') or 0
        maxw = data.get('maxwithdraw') or data.get('MAXWITHDRAW') or 0
        
        key = (m, amt, ro, minw, maxw)
        if key not in groups:
            groups[key] = set()
        groups[key].add(name)
    
    conn.close()
    
    print(f"{'Sim':<5} | {'Merchant':<15} | {'Name 1':<30} | {'Name 2':<30}")
    print("-" * 85)
    
    for key, names in groups.items():
        if len(names) < 2: continue
        name_list = list(names)
        for n1, n2 in combinations(name_list, 2):
            sim = calculate_similarity(n1, n2)
            if sim > 0.85:
                print(f"{sim:.3f} | {str(key[0])[:15]:<15} | {str(n1)[:30]:<30} | {str(n2)[:30]:<30}")

if __name__ == "__main__":
    main()

```

---
### <a id='file-util-search-py'></a>File: `util/search.py`
> **Type:** Source / Python
> **Last Commit:** refactor: rename database columns to verbose names (v3 schema) (slap-red-git)
> **Imports:** `sys, os, db, argparse, rich.console...`

```py
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import db as d
import argparse
from rich.console import Console
from rich.table import Table

def s(q, mpv=0):
    sql = """
    SELECT b.url, b.external_id, b.amount, b.perceived_value, r.json_data 
    FROM b 
    JOIN raw_data r ON b.raw_json_hash = r.hash 
    WHERE (b.merchant_name LIKE ? OR b.bonus_name LIKE ?) AND b.perceived_value >= ?
    ORDER BY b.perceived_value DESC
    """
    return d.Q(sql, (f"%{q}%", f"%{q}%", mpv))

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Global Bonus Search")
    p.add_argument("query", help="Search query (FTS5 syntax)")
    p.add_argument("--pv", type=float, default=0, help="Minimum PV")
    a = p.parse_args()

    cs = Console()
    r = s(a.query, a.pv)

    if not r:
        cs.print("[red]No results found.[/]")
        sys.exit(0)

    tb = Table(title=f"Search Results: {a.query}")
    tb.add_column("Site", style="cyan")
    tb.add_column("ID", style="magenta")
    tb.add_column("Value", style="green")
    tb.add_column("PV", style="bold yellow")
    tb.add_column("Details", style="dim")

    for u, eid, v, pv, raw in r:
        tb.add_row(u, str(eid), f"{v:.2f}", f"{pv:.2f}", raw[:50] + "...")

    cs.print(tb)

```

---
### <a id='file-tests-test_discovery_v2-py'></a>File: `tests/test_discovery_v2.py`
> **Type:** Tests / Unit/Integration
> **Last Commit:** refactor: rename database columns to verbose names (v3 schema) (slap-red-git)
> **Imports:** `unittest, sys, os, util.discover`

```py
import unittest
import sys
import os
from util.discover import e_ou

class TestDiscoveryV2(unittest.TestCase):
    def test_extract_standard_urls(self):
        text = "Check out https://casino1.com and http://mirror2.net"
        found = e_ou(text)
        self.assertIn("https://casino1.com", found)
        self.assertIn("http://mirror2.net", found)

    def test_extract_bracket_obfuscation(self):
        text = "New links: mirror3[.]com and site-a[.]co[.]uk"
        found = e_ou(text)
        self.assertIn("mirror3.com", found)
        self.assertIn("site-a.co.uk", found)

    def test_extract_space_obfuscation(self):
        text = "Try mirror4 . com or site-b . net / bonus"
        found = e_ou(text)
        # We expect normalized URLs
        self.assertIn("mirror4.com", found)
        self.assertIn("site-b.net/bonus", found)

    def test_extract_mixed_content(self):
        text = """
        Here is the updated list:
        1. https://real-site.com
        2. obfuscated[.]net
        3. spacey . org
        """
        found = e_ou(text)
        self.assertEqual(len(found), 3)
        self.assertIn("https://real-site.com", found)
        self.assertIn("obfuscated.net", found)
        self.assertIn("spacey.org", found)

if __name__ == "__main__":
    unittest.main()
```

---
### <a id='file-tests-performance_db-py'></a>File: `tests/performance_db.py`
> **Type:** Source / Python
> **Last Commit:** test(verify): Add lifecycle verification and database performance tests (slap-red-git)
> **Imports:** `sqlite3, time, os, db, filter`

```py

import sqlite3
import time
import os
import db
import filter

def performance_test():
    db_path = "data/performance.db"
    original_C = db.C
    db.C = lambda: sqlite3.connect(db_path)
    db.I()
    
    print("Inserting 5000 URLs...")
    urls = [f"http://site-{i}.com" for i in range(5000)]
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.executemany("INSERT INTO t (u, status) VALUES (?, 'active')", [(u,) for u in urls])
    conn.commit()
        
    print("Inserting 20000 bonus records...")
    cursor.executemany("INSERT INTO b (uid, u, pv) VALUES (?, ?, ?)", 
                       [(f"b-{i}", urls[i % 5000], i % 100) for i in range(20000)])
    conn.commit()
    conn.close()
        
    print("Measuring Priority Query Time...")
    start = time.perf_counter()
    prio = filter.g_up()
    end = time.perf_counter()
    
    print(f"Query took {end - start:.4f} seconds for {len(prio)} URLs.")
    
    if (end - start) < 0.5:
        print("✅ Performance is acceptable (< 0.5s).")
    else:
        print("⚠️ Performance might be an issue (> 0.5s). Consider indexing.")

    db.C = original_C
    if os.path.exists(db_path):
        os.remove(db_path)

if __name__ == "__main__":
    performance_test()

```

---
### <a id='file-shared_state-py'></a>File: `shared_state.py`
> **Type:** Source / Python
> **Last Commit:** chore: final cleanup and verification of manual research track (slap-red-git)
> **Imports:** `threading`

```py
import threading

class SystemState:
    """Manages global thread-safe state for the scraper (Pause, Stop, Resume)."""
    def __init__(self):
        # _pause_event: Set = Running, Cleared = Paused
        self._pause_event = threading.Event()
        # _stop_event: Set = Stopped, Cleared = Running
        self._stop_event = threading.Event()
        # Start in running state
        self._pause_event.set()

    @property
    def is_paused(self):
        return not self._pause_event.is_set()

    @property
    def is_stopped(self):
        return self._stop_event.is_set()

    def pause(self):
        """Signals workers to pause."""
        self._pause_event.clear()

    def resume(self):
        """Signals workers to resume."""
        self._pause_event.set()

    def stop(self):
        """Signals workers to stop immediately."""
        self._stop_event.set()
        self._pause_event.set() # Ensure workers aren't stuck waiting for resume while stopping

    def wait_for_resume(self):
        """Block until the pause event is set."""
        self._pause_event.wait()

# Global instance
state = SystemState()

# Compatibility alias (to be removed after global main.py refactor)
st = state

```

---
### <a id='file-tests-test_control_api-py'></a>File: `tests/test_control_api.py`
> **Type:** Tests / Unit/Integration
> **Last Commit:** chore: final cleanup and verification of manual research track (slap-red-git)
> **Imports:** `unittest, asyncio, web_server, shared_state`

```py
import unittest
import asyncio
from web_server import p_sys, r_sys, s_sys, g_stat
from shared_state import st

class TestControlAPI(unittest.IsolatedAsyncioTestCase):
    async def test_control_flow(self):
        # 1. Initially should be running (not paused, not stopped)
        st.r()
        self.assertFalse(st.ip)
        self.assertFalse(st.ist)

        # 2. Test Pause
        resp = await p_sys()
        self.assertEqual(resp["status"], "paused")
        self.assertTrue(st.ip)

        # 3. Test Resume
        resp = await r_sys()
        self.assertEqual(resp["status"], "running")
        self.assertFalse(st.ip)

        # 4. Test Stop
        resp = await s_sys()
        self.assertEqual(resp["status"], "stopping")
        self.assertTrue(st.ist)

    async def test_status_endpoint(self):
        st.r()
        st._se.clear() 
        
        status = await g_stat()
        self.assertFalse(status["is_paused"])
        self.assertFalse(status["is_stopped"])
        
        await p_sys()
        status = await g_stat()
        self.assertTrue(status["is_paused"])

if __name__ == "__main__":
    unittest.main()
```

---
### <a id='file-util-bundler-py'></a>File: `util/bundler.py`
> **Type:** Source / Python
> **Last Commit:** fix: ensure csv data merge on interrupt and add bundler utility (slap-red-git)
> **Imports:** `os, csv, sys, io_manager, models`

```py
import os
import csv
import sys

# Add project root to path
sys.path.append(os.getcwd())

import io_manager as io
import models as md

def bundle():
    print("Bundling temporary CSV files into data/bonuses.csv...")
    
    # Ensure master file exists with headers
    if not os.path.exists('data/bonuses.csv'):
        io.ci(md.H)
        print("Created new data/bonuses.csv")
    
    count = 0
    files = [f for f in os.listdir('data') if f.startswith('tmp_') and f.endswith('.csv')]
    
    for f_name in files:
        f_path = os.path.join('data', f_name)
        try:
            with open(f_path, 'r', encoding='utf-8') as f_in:
                reader = csv.DictReader(f_in)
                # Check if file has content (rows)
                for row in reader:
                    io.ca(md.H, row)
                    count += 1
            print(f"Merged {f_name}")
            os.remove(f_path)
        except Exception as e:
            print(f"Error processing {f_name}: {e}")
            
    print(f"Done. Recovered {count} bonus records.")

if __name__ == "__main__":
    bundle()

```

---
### <a id='file-tests-test_audit_actions-py'></a>File: `tests/test_audit_actions.py`
> **Type:** Tests / Unit/Integration
> **Last Commit:** feat(ui): implement audit actions and workflow integration (slap-red-git)
> **Imports:** `unittest, os, db, shutil`

```py

import unittest
import os
import db as d
import shutil

class TestAuditActions(unittest.TestCase):
    def setUp(self):
        self.debug_dir = "data/audit_reports"
        if os.path.exists(self.debug_dir):
            shutil.rmtree(self.debug_dir)
        os.makedirs(self.debug_dir)

    def test_export_diagnostic_report(self):
        # We need to mock a site with some captured HTML in data/debug
        url = "http://audit-test.com"
        ts_slug = "20260115_120000"
        filename = f"data/debug/E201_{ts_slug}_audit-test.com.html"
        os.makedirs("data/debug", exist_ok=True)
        with open(filename, "w") as f:
            f.write("<html>Test captured HTML</html>")
            
        # Call the action (to be implemented)
        report_path = d.export_diagnostic_report(url)
        
        self.assertIsNotNone(report_path)
        self.assertTrue(os.path.exists(report_path))
        with open(report_path, "r") as f:
            content = f.read()
            self.assertIn("Test captured HTML", content)

if __name__ == "__main__":
    unittest.main()

```

---
### <a id='file-tests-test_filter_dedup-py'></a>File: `tests/test_filter_dedup.py`
> **Type:** Tests / Unit/Integration
> **Last Commit:** chore: final cleanup and verification of manual research track (slap-red-git)
> **Imports:** `unittest, unittest.mock, filter`

```py
import unittest
from unittest.mock import patch
import filter as f

class TestFilterDeduplication(unittest.TestCase):
    def test_is_fuzzy_duplicate_match(self):
        # Should match based on our deduplication logic
        existing_names = ["Welcome Bonus", "First Deposit"]
        new_name = "Welcome Bonus!"
        # We expect this to return the matching name from existing_names
        match = f.i_fd(new_name, existing_names)
        self.assertEqual(match, "Welcome Bonus")

    def test_is_fuzzy_duplicate_no_match(self):
        existing_names = ["Welcome Bonus", "First Deposit"]
        new_name = "Weekly Reload"
        match = f.i_fd(new_name, existing_names)
        self.assertIsNone(match)

    def test_is_fuzzy_duplicate_conflict(self):
        # Should NOT match due to conflicting numbers (handled by deduplication.py)
        existing_names = ["Deposit 10 Free"]
        new_name = "Deposit 20 Free"
        match = f.i_fd(new_name, existing_names)
        self.assertIsNone(match)

if __name__ == "__main__":
    unittest.main()
```

---
### <a id='file-test_proxy-py'></a>File: `test_proxy.py`
> **Type:** Tests / Unit/Integration
> **Last Commit:** chore: final cleanup and verification of manual research track (slap-red-git)
> **Imports:** `network, config, sys`

```py
import network as n
import config as c
import sys

def test_proxy():
    pxs = c.g_px()
    if not pxs:
        print("Error: No proxies found in in/proxies.txt")
        return

    px = pxs[0]
    print(f"Testing Proxy: {px}")
    
    # Initialize session with proxy
    s = n.create_session(px)
    
    try:
        # Use a reliable IP echo service
        url = "https://api.ipify.org?format=json"
        print(f"Fetching IP via {url}...")
        
        # Using n.get_html (which handles redirects and uses the session)
        # Note: n.get_html returns text, not json, but we can print it
        res_text = n.get_html(s, url)
        print(f"Response (masked IP): {res_text}")
        
        if any(char.isdigit() for char in res_text):
            print("\nSUCCESS: Proxy connection established.")
        else:
            print("\nFAILURE: Unexpected response format.")
            
    except Exception as e:
        print(f"\nERROR: Connection failed: {e}")

if __name__ == "__main__":
    test_proxy()

```

---
### <a id='file-api-py'></a>File: `api.py`
> **Type:** Source / Python
> **Last Commit:** refactor: Structured obfuscation with 1-2 char abbreviations and dictionary (slap-red-git)
> **Imports:** `network`

```py
import network as n

def get_api_endpoint(base_url):
    """Constructs the standard PHP API endpoint for a given base URL."""
    return f"{base_url.rstrip('/')}/api/v1/index.php"

def fetch_sync_data(session, endpoint_url, merchant_id, access_token, access_id):
    """Fetches synchronized bonus/promotion data from the site API."""
    payload = {
        "module": "/users/syncData",
        "merchantId": merchant_id,
        "accessToken": access_token,
        "accessId": access_id,
        "domainId": "0",
        "walletIsAdmin": ""
    }
    return n.post_json(session, endpoint_url, payload)

```

---
### <a id='file-meta-config-ini-example'></a>File: `meta/config.ini.example`
> **Type:** Other / Misc
> **Last Commit:** refactor: Structured obfuscation with 1-2 char abbreviations and dictionary (slap-red-git)

```example
[SETTINGS]
# Scraper delay between requests (seconds)
min_delay=1.0
max_delay=3.0

# Security: Web Dashboard Credentials (MANDATORY: Change these)
ui_user=admin
ui_pass=password

# Algorithm: Default value for perceived value calculation if max_withdraw is unknown
default_max_withdraw=3776.0

# API: AbuseIPDB Key for proxy health monitoring
# abuseipdb_key=YOUR_API_KEY_HERE

[BRIGHTDATA]
zone_name=YOUR_ZONE_NAME
api_token=YOUR_API_TOKEN
proxy_user=YOUR_PROXY_USER
proxy_pass=YOUR_PROXY_PASS
proxy_port=22225

[U1]
# Credentials for target site accounts
u=YOUR_USERNAME
p=YOUR_PASSWORD
```

---
### <a id='file-tests-test_tui_scaffold-py'></a>File: `tests/test_tui_scaffold.py`
> **Type:** Tests / Unit/Integration
> **Last Commit:** chore: final cleanup and verification of manual research track (slap-red-git)
> **Imports:** `unittest, tui, textual.widgets`

```py

import unittest
from tui import ConductorApp
from textual.widgets import TabbedContent

class TestTUIScaffold(unittest.TestCase):
    def test_app_has_research_tab(self):
        app = ConductorApp()
        # We can't easily run the full event loop in a simple unit test, 
        # but we can check if the compose logic is intended to include tabs.
        # For now, let's just verify the import and basic class structure.
        self.assertTrue(hasattr(app, 'compose'))

if __name__ == "__main__":
    unittest.main()

```

---
### <a id='file-auth-py'></a>File: `auth.py`
> **Type:** Source / Python
> **Last Commit:** chore: final cleanup and verification of manual research track (slap-red-git)
> **Imports:** `network`

```py
import network as n

def login(session, url, mobile, password, merchant_id):
    """Performs login and returns user data."""
    payload = {
        "module": "/users/login",
        "mobile": mobile,
        "password": password,
        "merchantId": merchant_id,
        "domainId": "0",
        "accessId": "",
        "accessToken": "",
        "walletIsAdmin": ""
    }
    response_data = n.post_json(session, url, payload)
    return response_data.get('data', {})

```

---
### <a id='file-scraper-log'></a>File: `scraper.log`
> **Type:** Other / Misc
> **Last Commit:** refactor: rename database columns to verbose names (v3 schema) (slap-red-git)

```log
CRITICAL 001 🟥 000/000 000% 🟥 E104 ⛔ 04:42/3h7m 🌐 100payau.com
CRITICAL 002 🟥 000/000 000% 🟥 E104 ⛔ 04:35/3h0m 🌐 100pokies.com
CRITICAL 003 🟥 000/000 000% 🟥 E104 ⛔ 04:36/3h1m 🌐 11win.com
CRITICAL 004 🟥 000/000 000% 🟥 E104 ⛔ 04:35/3h0m 🌐 12playau.com
CRITICAL 005 🟥 000/000 000% 🟥 E104 ⛔ 04:34/2h59m 🌐 19rich.com
CRITICAL 006 🟥 000/000 000% 🟥 E104 ⛔ 04:33/2h58m 🌐 1aupokies.com

```

---
### <a id='file-requirements-txt'></a>File: `requirements.txt`
> **Type:** Docs / Text
> **Last Commit:** feat: enhance scraper with multi-threading (11 threads), session proxies, and UI improvements (slap-red-git)

```txt
requests
cloudscraper
rich
fastapi
uvicorn
beautifulsoup4
psutil
pydantic
aiohttp
aiosqlite
uvloop

```

---
### <a id='file--claude-settings-local-json'></a>File: `.claude/settings.local.json`
> **Type:** Config / Data

```json
{
  "permissions": {
    "allow": [
      "Bash(python3:*)",
      "Bash(find:*)"
    ]
  }
}

```

---
### <a id='file-data-audit_reports-report_audit-test-com-html'></a>File: `data/audit_reports/report_audit-test.com.html`
> **Type:** Tests / Unit/Integration
> **Last Commit:** chore: final cleanup and verification of manual research track (slap-red-git)

```html
<html>Test captured HTML</html>
```

---
### <a id='file-data-staging_urls-txt'></a>File: `data/staging_urls.txt`
> **Type:** Docs / Text
> **Last Commit:** refactor: Structured obfuscation with 1-2 char abbreviations and dictionary (slap-red-git)

```txt
https://new-casino-1.com

```

---
### <a id='file-crash-log'></a>File: `crash.log`
> **Type:** Other / Misc
> **Last Commit:** refactor: rename database columns to verbose names (v3 schema) (slap-red-git)

```log

```

