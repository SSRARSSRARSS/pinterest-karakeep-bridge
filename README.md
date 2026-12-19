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

1. Set the following environment variables:
   - `BOARD_URLS`: Comma-separated list of Pinterest board URLs to import
   - `KARAKEEP_URL`: Your Karakeep API URL
   - `KARAKEEP_KEY`: Your Karakeep API key

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

```bash
export BOARD_URLS="https://pinterest.com/user/boardName1/,https://pinterest.com/user/boardName2/"
export KARAKEEP_URL="https://karakeep.example.com/api"
export KARAKEEP_KEY="your-api-key"
python pinteresGrabber.py
```

## Examples

### Import a single board

```bash
BOARD_URLS="https://pinterest.com/user/boardName/" \
KARAKEEP_URL="https://karakeep.example.com/api" \
KARAKEEP_KEY="your-api-key" \
python pinteresGrabber.py
```

### Import multiple boards

Separate board URLs with commas and spaces are optional:

```bash
export BOARD_URLS="https://pinterest.com/user/boardA/, https://pinterest.com/user/boardB/, https://pinterest.com/user/boardC/"
export KARAKEEP_URL="https://karakeep.example.com/api"
export KARAKEEP_KEY="your-api-key"
python pinteresGrabber.py
```

### Using a `.env` file

Create a `.env` file (do not commit it):

```dotenv
BOARD_URLS=https://pinterest.com/user/boardName1/,https://pinterest.com/user/boardName2/
KARAKEEP_URL=https://karakeep.example.com/api
KARAKEEP_KEY=your-api-key
```

Then load it before running:

```bash
set -a
. ./.env
set +a
python pinteresGrabber.py
```

### Run from a cron job (daily at 03:00)

```cron
0 3 * * * cd /path/to/pinterestGrabber && env BOARD_URLS="https://pinterest.com/user/boardName/" KARAKEEP_URL="https://karakeep.example.com/api" KARAKEEP_KEY="your-api-key" python3 pinteresGrabber.py >> import.log 2>&1
```

## Output

Each new bookmark is tagged with `pinterest{boardName}` where `boardName` is extracted from the board URL.