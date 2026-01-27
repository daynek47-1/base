# Plan: Discovery v2 (Recursive Crawling)

## Phase 1: Obfuscation-Aware Extraction (TDD) [checkpoint: 2416362]
- [x] Task: Write unit tests in `tests/test_discovery_v2.py` for a new `extract_obfuscated_urls(text)` function that identifies `example[.]com`, `site-a . com`, and standard `href` links. f6a6b94
- [x] Task: Implement the regex-based extraction logic in `util/discover.py`. f6a6b94
- [x] Task: Conductor - User Manual Verification 'Obfuscation-Aware Extraction' (Protocol in workflow.md)

## Phase 2: Multi-Tier Crawling Engine [checkpoint: 6d2f46f]
- [x] Task: Write tests to verify the Level 2 recursion limit (Seed -> Candidate -> Mirror) and ensure the crawler doesn't drift into Level 3. f6a6b94
- [x] Task: Refactor the `f_nu` (fetch new urls) function in `util/discover.py` to return metadata about found links (potential "List Pages" vs. direct mirror candidates). 1b92f1d
- [x] Task: Implement the recursive `r_d` logic that visits Level 1 candidates if they match our keyword criteria. 1b92f1d
- [x] Task: Conductor - User Manual Verification 'Multi-Tier Crawling Engine' (Protocol in workflow.md)

## Phase 3: Keyword & Container Isolation
- [ ] Task: Write tests for `is_list_page(html, keywords)` and `extract_from_container(html, keywords)` to ensure links are only pulled from relevant sections.
- [ ] Task: Implement keyword-based container isolation in `util/discover.py` using BeautifulSoup to find the closest common parent of our target keywords and lists.
- [ ] Task: Implement the domain blacklist (Social Media, Big Tech) to filter out noise.
- [ ] Task: Conductor - User Manual Verification 'Keyword & Container Isolation' (Protocol in workflow.md)

## Phase 4: Workflow Integration & Output
- [ ] Task: Update the discovery loop to save results to `data/found_links.txt` in the format: `MIRROR_URL,SOURCE_URL,TIMESTAMP`.
- [ ] Task: Implement a deduplication check to avoid adding the same URL twice in one run.
- [ ] Task: Conductor - User Manual Verification 'Workflow Integration & Output' (Protocol in workflow.md)

## Phase 5: Verification & Polish
- [ ] Task: Run a manual audit of the crawler using 2-3 known Australian casino listicles.
- [ ] Task: Ensure the TUI Logs correctly report discovery progress ("Found 15 candidates on Level 2").
- [ ] Task: Final code cleanup and documentation update.
- [ ] Task: Conductor - User Manual Verification 'Verification & Polish' (Protocol in workflow.md)
