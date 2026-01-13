# Brainstorm: Feature 11 - Automated URL Discovery

## Objective
Find new casino mirror sites and add them to a staging list for review.

## Technical Strategy
- **Seed Sites:** Affiliate review pages (e.g., "Top 10 Casinos 2026").
- **Crawl Logic:** 
  - Fetch page.
  - Find all `<a>` tags.
  - Filter out non-casino URLs (social media, google, etc.).
  - Deduplicate against `in/urls.txt` and `data/base.db`.
- **Approval:** Save results to `data/staging_urls.txt`.

# Plan: Feature 11 - URL Discovery

## Step 1: Crawler Implementation
- Create `discover.py`.
- Implement `fetch_new_urls(seed_url)` using `BeautifulSoup`.

## Step 2: Filtering
- Filter by domain pattern or keywords.
- Deduplicate against existing records.

## Step 3: Verification
- Mock an affiliate page.
- Verify `discover.py` extracts the correct new URLs and saves them to staging.
