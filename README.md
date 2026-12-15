# Pinterest to Karakeep Bookmark Importer

A Python script that imports Pinterest board pins as bookmarks into Karakeep.

## What it does

1. Fetches all pins from specified Pinterest boards
2. Compares them against existing Karakeep bookmarks
3. Adds new pins as bookmarks with a tag derived from the board name

## Requirements

- Python 3.8+
- `pinterest_downloader` package
- `requests` package

## Setup

1. Edit this file to configure your Pinterest boards and Karakeep credentials:
   - `board_url_arr`: List of Pinterest board URLs to import
   - `karakeep_url`: Your Karakeep API URL
   - `karakeep_key`: Your Karakeep API key

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

```bash
python pinterest_to_karakeep.py
```

## Output

Each new bookmark is tagged with `pinterest{boardName}` where `boardName` is extracted from the board URL.