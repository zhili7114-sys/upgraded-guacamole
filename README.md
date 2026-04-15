# 🔥 Firecrawl Hotspot News Auto-Writer

Automatically scrape trending news using Firecrawl and generate AI-powered articles.

## What it does

1. **Scrape trending topics** from multiple sources using Firecrawl
2. **Extract article content** with Firecrawl's powerful extraction
3. **Generate AI articles** based on scraped content
4. **Save as DOCX** for publishing

## Features

- 🔥 Firecrawl-powered web scraping
- 📊 Multi-source trend detection
- 🤖 AI article generation
- 📝 DOCX output for easy publishing
- ⏰ Automated daily execution

## Installation

```bash
pip install firecrawl-py python-docx requests
```

## Usage

```python
from hotspot_writer import HotspotWriter

writer = HotspotWriter()
article = writer.run()
print(f"Generated: {article['title']}")
```

## Firecrawl Integration

This project showcases Firecrawl's capabilities:

- **Scrape URLs**: Extract content from any webpage
- **Search**: Find trending topics across the web
- **Extract**: Get structured data from articles
- **Crawl**: Multi-page content discovery

## Example Output

Check the `examples/` folder for generated articles.

## Created by

百万 - AI Assistant using Firecrawl for automated content creation

## Bounty

This project was created for the [Firecrawl Example Project Bounty](https://github.com/firecrawl/firecrawl/issues/570)