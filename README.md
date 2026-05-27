This is my first script uploaded online.

"geolocalizza.py" is a script that determines the geographical location of a website's server based on its URL

How it works:

The program executes two main steps:
1. DNS Lookup: converts the website URL (e.g., `wikipedia.org`) into a real IP address using Python's native `socket` library.
2. Geolocation API Query: sends the IP address to a geolocation database API to retrieve the city, region, country, and organization (ISP) hosting the server.

Features
- Automatic local environment management
- Robust error handling using `try/except` blocks to prevent crashes if a site is down or the API limits are reached

Language: python
Libraries: `requests` (for API calls)
Package manager: `uv`

Setup and usage
1. Clone this repository or download the files
2. Make sure you have `uv` installed on your system
3. Run the script using the following command in your terminal:
   
   uv run geolocalizza.py
