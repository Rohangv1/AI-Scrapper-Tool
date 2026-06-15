# AI-Powered Universal Web Scraper

This is a powerful, AI-driven command-line web scraper that leverages **Apify** to navigate websites (bypassing blocks) and **Google Gemini** to extract precise structured data (JSON) based on your natural language instructions.

## Prerequisites

- Python 3.x
- [Apify](https://apify.com/) API Token
- [Google Gemini](https://ai.google.dev/) API Key

## Setup

1. **Clone the repository** (or download the source):
   ```bash
   git clone <your-repo-url>
   cd "scapper tool"
   ```

2. **Set up a virtual environment** (recommended):
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables**:
   Create a `.env` file in the root directory and add your API keys:
   ```env
   APIFY_API_TOKEN=your_apify_token_here
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

## Usage

You can run the scraper from the command line by passing the target URL and your extraction prompt:

```bash
python agent_scraper.py "<URL>" "<EXTRACTION_PROMPT>"
```

### Example

```bash
python agent_scraper.py "https://example.com" "Extract the main title and the description"
```

The script will:
1. Trigger an Apify Actor (`website-content-crawler`) to fetch the page content as Markdown.
2. Send the Markdown content to Gemini 2.5 Flash along with your extraction instructions.
3. Output the extracted data as formatted JSON.

---

## Notes for AI Agents

If you are an AI Agent operating this tool on behalf of a user, follow these steps:

1. Use your `run_command` (or equivalent) tool to execute the `agent_scraper.py` script.
2. Pass the URL and the user's extraction instructions as arguments.

### Example Agent Command

```bash
/path/to/repo/.venv/bin/python /path/to/repo/agent_scraper.py "https://example.com" "Extract the main title and the description"
```

* The script outputs structured JSON to standard output and logs to standard error.
* Read the resulting JSON and present it nicely to the user.
