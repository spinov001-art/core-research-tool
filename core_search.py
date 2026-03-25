"""CORE Research Tool — Search 260M+ papers across 10K+ repositories."""
import requests, argparse

BASE = "https://api.core.ac.uk/v3"

def search(topic, api_key, top=5):
    headers = {"Authorization": f"Bearer {api_key}"}
    resp = requests.get(f"{BASE}/search/works", headers=headers, params={"q": topic, "limit": top})
    data = resp.json()
    print(f"\nFound {data['meta']['count']:,} papers for '{topic}'\n")
    for p in data["results"]:
        has_ft = "Full text" if p.get("fullText") else "Abstract only"
        print(f"[{p.get('yearPublished','N/A')}] {p['title']}")
        print(f"  {has_ft} | DOI: {p.get('doi','N/A')}")
        print()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Search CORE academic database")
    parser.add_argument("--topic", required=True)
    parser.add_argument("--key", required=True, help="CORE API key")
    parser.add_argument("--top", type=int, default=5)
    args = parser.parse_args()
    search(args.topic, args.key, args.top)
