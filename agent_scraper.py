import os
import sys
import argparse
import json
from dotenv import load_dotenv
from apify_client import ApifyClient
from google import genai
from google.genai import types

def main():
    parser = argparse.ArgumentParser(description="Agent Scraper Tool")
    parser.add_argument("url", help="The URL to scrape")
    parser.add_argument("prompt", help="The extraction instructions for the AI")
    args = parser.parse_args()

    # Load environment variables from .env file
    load_dotenv()
    apify_token = os.getenv("APIFY_API_TOKEN")
    gemini_token = os.getenv("GEMINI_API_KEY")

    if not apify_token or apify_token == "your_apify_token_here":
        print("Error: APIFY_API_TOKEN is missing or not configured in .env", file=sys.stderr)
        sys.exit(1)
    if not gemini_token or gemini_token == "your_gemini_api_key_here":
        print("Error: GEMINI_API_KEY is missing or not configured in .env", file=sys.stderr)
        sys.exit(1)

    print(f"Scraping URL: {args.url}...", file=sys.stderr)
    client = ApifyClient(apify_token)

    run_input = {
        "startUrls": [{"url": args.url}],
        "maxCrawlPages": 1,
        "crawlerType": "playwright:chromium",
    }
    
    print("Triggering Apify (website-content-crawler)...", file=sys.stderr)
    run = client.actor("apify/website-content-crawler").call(run_input=run_input)
    
    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
    if not items:
        print("Error: No data extracted by Apify.", file=sys.stderr)
        sys.exit(1)

    markdown_content = items[0].get("markdown", "")
    if not markdown_content:
        # Fallback to text if markdown isn't available
        markdown_content = items[0].get("text", "")
    
    print("Apify scrape complete. Processing with Gemini AI...", file=sys.stderr)
    
    # Initialize Gemini client
    ai_client = genai.Client(api_key=gemini_token)
    
    full_prompt = f"""
    You are an expert data extractor. Given the following markdown content scraped from a webpage, 
    please extract the specific details requested. Output ONLY valid JSON representing the extracted data.
    
    REQUESTED DETAILS: {args.prompt}
    
    MARKDOWN CONTENT:
    {markdown_content}
    """

    try:
        response = ai_client.models.generate_content(
            model='gemini-2.5-flash',
            contents=full_prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.0
            )
        )
        # Print the final JSON to stdout so the agent can read it
        print(response.text)
    except Exception as e:
        print(f"Error during AI extraction: {str(e)}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
