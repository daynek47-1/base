import itertools
import argparse
import sys
import string
import re
import math
import emoji

def extract_emojis(input_str):
    if not input_str: return []
    if ',' in input_str:
        return [e if e.strip() or e == ' ' else e.strip() for e in input_str.split(',')]
    extracted = [match.chars for match in emoji.analyze(input_str, non_emoji=False)]
    if extracted:
        return extracted
    return [e for e in re.split(r'\s+', input_str) if e]

def get_gradient_generator(emojis, width):
    """Yields tuples creating a smooth gradient transition between adjacent emojis."""
    if not emojis:
        yield ()
        return
    if width < 1:
        yield ()
        return
    if len(emojis) == 1:
        yield (emojis[0],) * width
        return

    # Iterate through adjacent pairs
    for i in range(len(emojis) - 1):
        a = emojis[i]
        b = emojis[i+1]
        # Generate steps: AAA -> AAB -> ABB
        # We stop before BBB because BBB will be the start of the next pair (or final)
        for k in range(width):
            # k is number of B's
            num_a = width - k
            num_b = k
            yield (a,) * num_a + (b,) * num_b
    
    # Yield the final solid block of the last emoji
    yield (emojis[-1],) * width

def generate_achievement_matrix(all_emoji_sets, pattern_string, output_file, output_fmt, min_pct, max_pct, mode='full'):
    patterns = [p.strip() for p in pattern_string.split(",")]
    
    # Calculate widths for each set
    # parsed_patterns structure: list of lists of tuples
    # [ [('lit', 'x'), ('digit', set_idx, val)], ... ]
    parsed_patterns = []
    
    # We need to track max digit used for EACH set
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
    
    # Calculate widths and total permutations
    # Width is the max digit found for that set. If a set is provided but not referenced with digits,
    # we might still want to iterate it if it serves as a "multiplier" (like the old Set B behavior).
    # However, standard logic implies: width = max_digit. If max_digit is 0, width is 0?
    # Original logic: "width_b = max_digit_b if max_digit_b > 0 else (1 if emojis_b else 0)"
    # New logic: If set is present, default width is 1 if unused? No, if unused in pattern, it multiplies rows.
    
    set_widths = []
    set_totals = []
    
    print(f"Configuration for {len(all_emoji_sets)} sets (Mode: {mode}):")
    
    for i, e_set in enumerate(all_emoji_sets):
        w = max_digits[i]
        # If the set is NOT used in patterns (w=0), but provided, we treat it as width 1 for permutation purposes?
        # Or width 0?
        # Original script behavior for Set B: "width_b = ... else (1 if emojis_b else 0)"
        # This implies unused sets are iterated once (width 1) to multiply the output rows.
        if w == 0 and len(e_set) > 0:
            w = 1
        
        set_widths.append(w)
        
        count = 0
        if len(e_set) == 0:
            count = 1
        else:
            if mode == 'gradient':
                # Gradient count: (len-1)*width + 1
                if len(e_set) == 1:
                    count = 1
                else:
                    count = (len(e_set) - 1) * w + 1
            else:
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
        # We need itertools.product for EACH set based on its width
        # Then product of THOSE iterables
        
        per_set_generators = []
        for i, e_set in enumerate(all_emoji_sets):
            w = set_widths[i]
            if len(e_set) > 0:
                if mode == 'gradient':
                    per_set_generators.append(get_gradient_generator(e_set, w))
                else:
                    per_set_generators.append(itertools.product(e_set, repeat=w))
            else:
                per_set_generators.append([()]) # Dummy for empty set
        
        # Master generator: product of all set generators
        # Note: product(A, B) -> ((a_tuple), (b_tuple))
        master_gen = itertools.product(*per_set_generators)
        
        row_idx = 0
        for combined_tuple in master_gen:
            # combined_tuple is a tuple of tuples: ( (a1, a2), (b1,), (c1, c2, c3) )
            
            row = [str(row_idx)]
            for parts in parsed_patterns:
                col_str = ""
                for p_type, p1, p2 in parts:
                    if p_type == 'lit':
                        col_str += p1 # p1 holds char
                    elif p_type == 'digit':
                        # p1 is set_idx, p2 is digit_val
                        set_idx = p1
                        digit_val = p2
                        width = set_widths[set_idx]
                        current_tuple = combined_tuple[set_idx]
                        
                        # 1-based indexing: digit 1 -> index 0, digit 2 -> index 1, etc.
                        idx = digit_val - 1
                        
                        if 0 <= idx < width and len(current_tuple) > idx:
                            col_str += current_tuple[idx]
                        else:
                            col_str += "?"
                row.append(col_str)
            
            norm_idx = (row_idx / (total_perms - 1)) if total_perms > 1 else 1.0
            raw_percent = norm_idx * 100
            
            # Simplified achievement logic for generic sets
            if raw_percent >= 99.2: ach = "👑 Crown"
            elif raw_percent >= 98.4: ach = "🏆 Trophy"
            elif raw_percent >= 97.6: ach = "🥇 Gold"
            elif raw_percent >= 96.8: ach = "🥈 Silver"
            elif raw_percent >= 96.0: ach = "🥉 Bronze"
            else: 
                progress = raw_percent / 96.0
                scaled_pct = min_pct + (max_pct - min_pct) * progress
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
        
        r_in = input("Range (e.g. 0-100): ").strip()
        if r_in:
            r_parts = re.split(r'[-\s,]+', r_in)
            min_val = float(r_parts[0])
            max_val = float(r_parts[1]) if len(r_parts) > 1 else 100.0
        else:
            min_val, max_val = 0.0, 100.0
            
        generate_achievement_matrix(all_sets, patterns_str, output_val, format_val, min_val, max_val, mode='full')
    else:
        parser = argparse.ArgumentParser(description="Emoji Matrix Generator")
        # Allow -e multiple times: -e "setA" -e "setB" ...
        parser.add_argument("-e", "--emojis", action='append', help="Emoji set (can be used multiple times for Set A, B, C...)")
        # Keep -e2 for backward compatibility, mapped to appending to emojis list
        parser.add_argument("-e2", "--emojis2", type=str, help="Legacy: Emoji set B")
        
        parser.add_argument("-p", "--patterns", type=str, default="123,321")
        parser.add_argument("-o", "--output", type=str, default="achievement_matrix.md")
        parser.add_argument("-f", "--format", type=str, choices=['md', 'html'], default='md')
        parser.add_argument("-m", "--mode", type=str, choices=['full', 'gradient'], default='full', help="Generation mode: 'full' (all perms) or 'gradient' (smooth transitions)")
        parser.add_argument("--min", type=float, default=0.0)
        parser.add_argument("--max", type=float, default=100.0)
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

        generate_achievement_matrix(collected_sets, args.patterns, args.output, args.format, args.min, args.max, mode=args.mode)