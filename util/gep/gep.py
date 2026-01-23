import itertools
import argparse
import sys
import string
import re
import math
import json
import os

try:
    import emoji
except ImportError:
    emoji = None

PRESETS = {
    "hearts": "♥️ ,🧡,💛,💚,💙,💜,🩷,💖",
    "circles": "🔴,🟠,🟡,🟢,🔵,🟣,🟤,⚫,⚪",
    "cubes": "🟥,🟧,🟨,🟩,🟦,🟪,🟫,⬛,⬜",
    "moons": "🌑,🌒,🌓,🌔,🌕,🌖,🌗,🌘",
    "medals": "🥉,🥈,🥇,🎖️,🏆,👑,✨",
    "cubes_rp": "🟥,🟧,🟨,🟩,🟦,🟪",
    "circles_rp": "🔴,🟠,🟡,🟢,🔵,🟣",
    "hearts_rp": "♥️ ,🧡,💛,💚,💙,💜",
    "cubes_rb": "🟥,🟧,🟨,🟩,🟦,🟪,🟫,⬛",
    "spectrum": "🟥,🔴,♥️ ,🟧,🟠,🧡,🟨,🟡,💛,🟩,🟢,💚,🟦,🔵,💙,🟪,🟣,💜",
    "spectrum_rp": "🟥,🔴,♥️ ,🟧,🟠,🧡,🟨,🟡,💛,🟩,🟢,💚,🟦,🔵,💙,🟪,🟣,💜",
    "dimensions": "🟥,🟧,🟨,🟩,🟦,🟪,🔴,🟠,🟡,🟢,🔵,🟣,♥️ ,🧡,💛,💚,💙,💜",
    "dimensions_rp": "🟥,🟧,🟨,🟩,🟦,🟪,🔴,🟠,🟡,🟢,🔵,🟣,♥️ ,🧡,💛,💚,💙,💜"
}

def extract_emojis(input_str):
    if not input_str: return []
    
    # Resolve Presets
    low = input_str.lower().strip()
    if low in PRESETS:
        input_str = PRESETS[low]

    # After resolving preset, it should be a comma-separated string
    if ',' in input_str:
        return [e.strip() for e in input_str.split(',') if e.strip() or e == ' ']
    
    if emoji:
        extracted = [match.chars for match in emoji.analyze(input_str, non_emoji=False)]
        if extracted:
            return extracted
            
    # Fallback if no commas and no emoji lib
    return [e for e in re.split(r'\s+', input_str) if e]

DEFAULT_CONFIG = {
    "scoring_algo": "linear",
    "scoring_params": {},
    "ranks": [
        {"threshold": 99.2, "label": "👑 Crown"},
        {"threshold": 98.4, "label": "🏆 Trophy"},
        {"threshold": 97.6, "label": "🥇 Gold"},
        {"threshold": 96.8, "label": "🥈 Silver"},
        {"threshold": 96.0, "label": "🥉 Bronze"}
    ]
}

def load_config(config_path):
    if config_path and os.path.exists(config_path):
        try:
            with open(config_path, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"Warning: Failed to load config {config_path}: {e}")
    return DEFAULT_CONFIG

def calculate_score(raw_percent, algo, params):
    """
    Apply complexity curve to the raw linear percentage (0-100).
    Returns a modified percentage (0-100).
    """
    x = raw_percent / 100.0
    
    if algo == 'exponential':
        # x^exponent (e.g. x^2 pushes values lower, making high scores harder)
        exp = params.get('exponent', 2.0)
        y = x ** exp
    elif algo == 'logarithmic':
        # log(x + 1) / log(2) (pushes values higher)
        # simplistic implementation
        y = math.log(x + 1) / math.log(2)
    elif algo == 'sigmoid':
        # 1 / (1 + e^(-k*(x-0.5)))
        k = params.get('k', 10.0)
        # center at 0.5
        y = 1 / (1 + math.exp(-k * (x - 0.5)))
    else:
        # linear
        y = x
        
    return max(0.0, min(100.0, y * 100.0))

def generate_achievement_matrix(all_emoji_sets, pattern_string, output_file, output_fmt, min_pct, max_pct, mode='full', config_path=None):
    config = load_config(config_path)
    ranks = sorted(config.get('ranks', []), key=lambda r: r['threshold'], reverse=True)
    algo = config.get('scoring_algo', 'linear')
    params = config.get('scoring_params', {})

    patterns = [p.strip() for p in pattern_string.split(",")]
    
    # Calculate widths for each set
    parsed_patterns = []
    max_digits = {i: 0 for i in range(len(all_emoji_sets))}
    
    for pat in patterns:
        parts = []
        current_set_idx = 0 
        tokens = re.findall(r'([a-zA-Z])|(\d)|(.)', pat)
        for t_alpha, t_digit, t_lit in tokens:
            if t_alpha:
                potential_idx = ord(t_alpha.lower()) - ord('a')
                if 0 <= potential_idx < len(all_emoji_sets):
                    current_set_idx = potential_idx
                else:
                    parts.append(('lit', t_alpha, None))
            elif t_digit:
                d = int(t_digit)
                if d == 0:
                    parts.append(('lit', t_digit, None))
                else:
                    parts.append(('digit', current_set_idx, d))
                    if d > max_digits[current_set_idx]:
                        max_digits[current_set_idx] = d
            elif t_lit:
                parts.append(('lit', t_lit, None))
        parsed_patterns.append(parts)
    
    set_widths = []
    set_totals = []
    
    print(f"Configuration for {len(all_emoji_sets)} sets (Mode: {mode}):")
    
    # Calculate widths: use specific alpha width if present, else fallback to global max digit
    global_max_w = max(max_digits.values()) if max_digits else 1
    if global_max_w == 0: global_max_w = 1

    for i, e_set in enumerate(all_emoji_sets):
        w = max_digits[i]
        if w == 0: w = global_max_w
        set_widths.append(w)

    if mode == 'synchronized':
        # In synchronized mode, we expect all sets to have the same length
        max_len = max(len(s) for s in all_emoji_sets if s)
        total_perms = max_len
        print(f"  Synchronized Mode: Using max length {max_len}")
    elif mode in ['flood', 'cursor', 'shimmer']:
        # (N-1) * W + 1 perms for flood/cursor
        # For shimmer, we cycle N times
        total_perms = 0
        for i, e_set in enumerate(all_emoji_sets):
            if not e_set: continue
            w = set_widths[i]
            if mode == 'shimmer':
                count = len(e_set)
            else:
                count = (len(e_set) - 1) * w + 1
            set_totals.append(count)
            total_perms += count
        print(f"  {mode.capitalize()} Mode: {total_perms} total perms")
    else:
        for i, e_set in enumerate(all_emoji_sets):
            count = 0
            if len(e_set) == 0:
                count = 1
            else:
                w = set_widths[i]
                count = len(e_set) ** w
            set_totals.append(count)
            print(f"  Set {chr(65+i)}: {len(e_set)} items, Width {w} -> {count} variants")
        total_perms = math.prod(set_totals)

    print(f"Generating {total_perms} permutations (Stream Mode)...")

    with open(output_file, "w", encoding="utf-8", errors='replace') as f:
        cols = ["ID"] + [p.upper() for p in patterns] + ["ACHIEVEMENT"]
        if output_fmt == 'html':
            f.write("<!DOCTYPE html>\n<html>\n<head>\n<meta charset='UTF-8'>\n<style>\n")
            f.write("body{font-family:sans-serif; background:#1a1a1a; color:#eee}\n")
            f.write("table{border-collapse:collapse; width:100%; margin:20px 0}\n")
            f.write("th,td{border:1px solid #444; padding:8px; text-align:center}\n")
            f.write("th{background:#333; position:sticky; top:0}\n")
            f.write("tr:nth-child(even){background:#252525}\n")
            f.write("tr:hover{background:#333}\n")
            f.write("</style>\n</head>\n<body>\n")
            f.write(f"<h1>Achievement Matrix</h1>\n")
            for i, e_set in enumerate(all_emoji_sets):
                f.write(f"<p><strong>Set {chr(65+i)}:</strong> {' '.join(e_set)}</p>")
            f.write(f"<p><strong>Patterns:</strong> {', '.join(patterns)}<br>")
            f.write(f"<strong>Range:</strong> {min_pct}% - {max_pct}%<br>")
            f.write(f"<strong>Mode:</strong> {mode}<br>")
            f.write(f"<strong>Total Permutations:</strong> {total_perms}</p>\n")
            f.write("<table>\n<thead>\n<tr>\n")
            f.write("".join(f"<th>{c}</th>" for c in cols) + "\n")
            f.write("</tr>\n</thead>\n<tbody>\n")
        else:
            f.write(f"# Achievement Matrix\n\n")
            for i, e_set in enumerate(all_emoji_sets):
                f.write(f"**Set {chr(65+i)}:** {' '.join(e_set)}\n")
            f.write(f"**Patterns:** {', '.join(patterns)}\n")
            f.write(f"**Range:** {min_pct}% - {max_pct}%\n")
            f.write(f"**Mode:** {mode}\n")
            f.write(f"**Total Permutations:** {total_perms}\n\n")
            f.write("| " + " | ".join(cols) + " |\n")
            f.write("| " + " | ".join(["---"] * len(cols)) + " |\n")
        
        # Create generators for each set
        if mode == 'synchronized':
            # Create a generator that yields tuples of length N_sets
            # Each element in the tuple is the emoji for that set at index i
            max_len = total_perms
            
            def sync_gen():
                for idx in range(max_len):
                    current_row_tuple = []
                    for s_idx, e_set in enumerate(all_emoji_sets):
                        if not e_set:
                            current_row_tuple.append(())
                            continue
                        
                        # Use modulo to wrap around if sets have different lengths
                        val = e_set[idx % len(e_set)]
                        # Wrap in a tuple of width to satisfy the rest of the logic
                        # (Assume width 1 for sync mode or repeat the val)
                        w = max(1, max_digits[s_idx])
                        current_row_tuple.append((val,) * w)
                    yield tuple(current_row_tuple)
            
            master_gen = sync_gen()
        elif mode == 'flood':
            def flood_gen():
                for s_idx, e_set in enumerate(all_emoji_sets):
                    if not e_set: continue
                    w = set_widths[s_idx]
                    # Start with all first emoji
                    bg = e_set[0]
                    res_base = [() for _ in range(len(all_emoji_sets))]
                    res_base[s_idx] = (bg,) * w
                    yield tuple(res_base)
                    
                    for i in range(1, len(e_set)):
                        current = e_set[i]
                        prev = e_set[i-1]
                        # Transitions from full 'prev' to full 'current'
                        for step in range(1, w + 1):
                            # step is how many 'current' emojis are on the right
                            combined = (prev,) * (w - step) + (current,) * step
                            res = [() for _ in range(len(all_emoji_sets))]
                            res[s_idx] = combined
                            yield tuple(res)
            master_gen = flood_gen()
        elif mode == 'cursor':
            def cursor_gen():
                for s_idx, e_set in enumerate(all_emoji_sets):
                    if not e_set: continue
                    w = set_widths[s_idx]
                    bg = e_set[0]
                    res_base = [() for _ in range(len(all_emoji_sets))]
                    res_base[s_idx] = (bg,) * w
                    yield tuple(res_base)
                    
                    for i in range(1, len(e_set)):
                        char = e_set[i]
                        # Move char from right to left
                        for pos in range(w):
                            # pos 0 -> (bg, bg, char), pos 1 -> (bg, char, bg)
                            combined_list = [bg] * w
                            combined_list[w - 1 - pos] = char
                            res = [() for _ in range(len(all_emoji_sets))]
                            res[s_idx] = tuple(combined_list)
                            yield tuple(res)
            master_gen = cursor_gen()
        elif mode == 'shimmer':
            def shimmer_gen():
                for s_idx, e_set in enumerate(all_emoji_sets):
                    if not e_set: continue
                    w = set_widths[s_idx]
                    n = len(e_set)
                    for step in range(n):
                        # Each position is offset
                        combined = tuple(e_set[(step + i) % n] for i in range(w))
                        res = [() for _ in range(len(all_emoji_sets))]
                        res[s_idx] = combined
                        yield tuple(res)
            master_gen = shimmer_gen()
        else:
            per_set_generators = []
            for i, e_set in enumerate(all_emoji_sets):
                w = set_widths[i]
                if len(e_set) > 0:
                    per_set_generators.append(itertools.product(e_set, repeat=w))
                else:
                    per_set_generators.append([()]) # Dummy for empty set
            
            # Master generator: product of all set generators
            master_gen = itertools.product(*per_set_generators)
        
        row_idx = 0
        for combined_tuple in master_gen:
            row = [str(row_idx)]
            for parts in parsed_patterns:
                col_str = ""
                for p_type, p1, p2 in parts:
                    if p_type == 'lit':
                        col_str += p1
                    elif p_type == 'digit':
                        set_idx = p1
                        digit_val = p2
                        
                        # In stacked mode, digits pull from whichever set is active
                        if mode == 'stacked':
                            active_set_idx = -1
                            for i, t in enumerate(combined_tuple):
                                if t: 
                                    active_set_idx = i
                                    break
                            if active_set_idx != -1:
                                current_tuple = combined_tuple[active_set_idx]
                                width = set_widths[active_set_idx]
                                idx = digit_val - 1
                                if 0 <= idx < width and len(current_tuple) > idx:
                                    col_str += current_tuple[idx]
                                else: col_str += "?"
                            else: col_str += "?"
                        elif mode == 'synchronized':
                            # Map digit D to Set D-1 if it exists, else fallback to current context
                            target_set_idx = (digit_val - 1) if (digit_val - 1) < len(all_emoji_sets) else set_idx
                            width = set_widths[target_set_idx]
                            current_tuple = combined_tuple[target_set_idx]
                            idx = 0 # In sync mode, tuple is usually (val,) * width, so any index 0..W-1 is same
                            if 0 <= idx < len(current_tuple):
                                col_str += current_tuple[idx]
                            else: col_str += "?"
                        else:
                            width = set_widths[set_idx]
                            current_tuple = combined_tuple[set_idx]
                            idx = digit_val - 1
                            if 0 <= idx < width and len(current_tuple) > idx:
                                col_str += current_tuple[idx]
                            else:
                                col_str += "?"
                row.append(col_str)
            
            norm_idx = (row_idx / (total_perms - 1)) if total_perms > 1 else 1.0
            raw_percent = norm_idx * 100
            
            # Apply complexity scoring
            final_score = calculate_score(raw_percent, algo, params)
            
            # Determine Rank
            ach = None
            for r in ranks:
                if final_score >= r['threshold']:
                    ach = r['label']
                    break
            
            if not ach:
                # If no rank met, show the raw scaled percentage
                # Scale from min_pct to max_pct based on final_score
                # Note: config usually handles the "Top" tiers. 
                # The "bottom" is usually just the score.
                # Let's map final_score (0-100) to the user provided min-max range for display
                scaled_pct = min_pct + (max_pct - min_pct) * (final_score / 100.0)
                ach = f"{scaled_pct:.2f}%"
            
            row.append(ach)
            
            if output_fmt == 'html':
                f.write("<tr>" + "".join(f"<td>{x}</td>" for x in row) + "</tr>\n")
            else:
                f.write("| " + " | ".join(row) + " |\n")
            row_idx += 1

        if output_fmt == 'html':
            f.write("</tbody>\n</table>\n</body>\n</html>")
    print(f"Successfully generated {total_perms} rows in {output_file}")

if __name__ == "__main__":
    if len(sys.argv) == 1:
        print("Interactive Mode")
        try:
            num_sets = int(input("How many emoji sets? ").strip())
        except ValueError:
            num_sets = 1
        
        all_sets = []
        for i in range(num_sets):
            e_in = input(f"Emojis for Set {chr(65+i)}: ").strip()
            # Default for Set A if empty, others empty
            if i == 0 and not e_in:
                e_in = "🥉,🥈,🥇,🎖️,🏆,👑,✨"
            all_sets.append(extract_emojis(e_in))
            
        p_in = input("Patterns (use a1, b1 etc): ").strip()
        patterns_str = p_in if p_in else "123,321" # Default to Set A indices 1,2,3
        
        o_in = input("Output file: ").strip()
        output_val = o_in if o_in else "achievement_matrix.md"
        
        f_in = input("Format (md/html): ").strip().lower()
        format_val = f_in if f_in in ['md', 'html'] else 'md'

        m_in = input("Mode (full/synchronized/flood/cursor/shimmer): ").strip().lower()
        mode_val = m_in if m_in in ['full', 'synchronized', 'flood', 'cursor', 'shimmer'] else 'full'
        
        r_in = input("Range (e.g. 0-100): ").strip()
        if r_in:
            r_parts = re.split(r'[-\s,]+', r_in)
            min_val = float(r_parts[0])
            max_val = float(r_parts[1]) if len(r_parts) > 1 else 100.0
        else:
            min_val, max_val = 0.0, 100.0
        
        c_in = input("Config file (optional): ").strip()
        config_val = c_in if c_in else None
            
        generate_achievement_matrix(all_sets, patterns_str, output_val, format_val, min_val, max_val, mode=mode_val, config_path=config_val)
    else:
        parser = argparse.ArgumentParser(description="Emoji Matrix Generator")
        # Allow -e multiple times: -e "setA" -e "setB" ...
        parser.add_argument("-e", "--emojis", action='append', help="Emoji set (can be used multiple times for Set A, B, C...)")
        # Keep -e2 for backward compatibility, mapped to appending to emojis list
        parser.add_argument("-e2", "--emojis2", type=str, help="Legacy: Emoji set B")
        
        parser.add_argument("-p", "--patterns", type=str, default="123,321")
        parser.add_argument("-o", "--output", type=str, default="achievement_matrix.md")
        parser.add_argument("-f", "--format", type=str, choices=['md', 'html'], default='md')
        parser.add_argument("-m", "--mode", type=str, choices=['full', 'synchronized', 'flood', 'cursor', 'shimmer'], default='full', help="Generation mode: 'full', 'synchronized', 'flood' (fill), 'cursor' (active), or 'shimmer' (offset)")
        parser.add_argument("--min", type=float, default=0.0)
        parser.add_argument("--max", type=float, default=100.0)
        parser.add_argument("-c", "--config", type=str, help="Path to JSON config file for scoring and ranks")
        args = parser.parse_args()
        
        collected_sets = []
        if args.emojis:
            for e_str in args.emojis:
                collected_sets.append(extract_emojis(e_str))
        
        # Handle legacy -e2 or default if nothing provided
        if args.emojis2:
            # If -e was provided, append this. If not, this is set B (index 1)
            # But wait, if -e wasn't provided, we need a default Set A?
            if not collected_sets:
                 # Default Set A if absolutely nothing provided?
                 # No, if user provided -e2 but not -e, that's weird.
                 # Let's assume -e2 implies a second set.
                 pass
            collected_sets.append(extract_emojis(args.emojis2))
            
        if not collected_sets:
            # Default Set A
            collected_sets.append(extract_emojis("🥉,🥈,🥇,🎖️,🏆,👑,✨"))

        generate_achievement_matrix(collected_sets, args.patterns, args.output, args.format, args.min, args.max, mode=args.mode, config_path=args.config)