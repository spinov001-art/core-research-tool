# CORE Research Tool

Search 260M+ scientific papers across 10,000+ repositories using the free CORE API. Access full-text content from universities, preprint servers, and open-access journals worldwide.

## Features

- **Cross-repository search** — One API for arXiv, PubMed, university repos, and more
- **Full-text access** — 36M+ papers with actual content, not just metadata
- **Batch DOI lookup** — Resolve up to 100 DOIs at once
- **Research monitoring** — Track new publications in any field
- **Free API key** — No cost, generous rate limits (150 req/10s)

## Quick Start

```bash
pip install requests
# Get your free API key at https://core.ac.uk/services/api
python core_search.py --topic "machine learning" --top 10
```

## Usage

```python
import requests

API_KEY = "your_free_key"
BASE = "https://api.core.ac.uk/v3"
headers = {"Authorization": f"Bearer {API_KEY}"}

# Search papers
resp = requests.get(f"{BASE}/search/works", headers=headers, params={
    "q": "transformer neural networks",
    "limit": 5
})

for paper in resp.json()["results"]:
    print(f"{paper['title']} ({paper.get('yearPublished', 'N/A')})")
    has_text = "Yes" if paper.get("fullText") else "No"
    print(f"  Full text: {has_text} | DOI: {paper.get('doi', 'N/A')}")
```

## Why CORE?

| Feature | CORE | OpenAlex | Semantic Scholar | PubMed |
|---------|------|----------|-----------------|--------|
| Papers | 260M+ | 250M+ | 200M+ | 35M+ |
| Full Text | 36M+ | Links only | Links only | PMC only |
| Sources | 10K+ repos | Aggregated | CS-focused | Biomedical |

## Related Tools

- [OpenAlex Research Tool](https://github.com/spinov001-art/openalex-research-tool)
- [Semantic Scholar Research Tool](https://github.com/spinov001-art/semantic-scholar-research-tool)
- [arXiv Paper Downloader](https://github.com/spinov001-art/arxiv-paper-downloader)
- [All tools](https://github.com/spinov001-art?tab=repositories)

## Tutorial

[Full tutorial on Dev.to](https://dev.to/0012303/core-api-search-260m-scientific-papers-across-all-repositories-free-3oh1)

## License

MIT
