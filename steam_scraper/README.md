# Steam Game Market Analyzer

A web scraping project that collects game data from the official Steam store and stores it in MongoDB for business analysis.

## Business Objective
Analyze the evolution of the PC gaming market on Steam by tracking 20,000+ games to answer:
- How has the number of game releases grown over the years?
- Which review categories are most common?
- What is the average game price trend over time?
- Which years produced the most highly rated games?
- How has the free-to-play market grown over time?

## Tech Stack
- **Python** — core programming language
- **BeautifulSoup** — HTML parsing and web scraping
- **Requests** — fetching web pages
- **MongoDB Atlas** — cloud database for persistent storage
- **PyMongo** — Python driver for MongoDB
- **python-dotenv** — secure credential management

## Project Structure
steam_scraper/
├── scraper.py        # Scrapes game data from Steam store
├── cleaner.py        # Cleans and processes raw scraped data
├── analysis.py       # Runs business objective queries on MongoDB
├── requirements.txt  # Python dependencies
└── .env.example      # Environment variable template

## Setup Instructions

### 1. Clone the repository
git clone https://github.com/hamzakazi511-eng/steam-scraper.git
cd steam-scraper/steam_scraper

### 2. Install dependencies
pip install -r requirements.txt

### 3. Configure environment
Create a .env file in the steam_scraper folder:
MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/?appName=AppName

### 4. Run the scraper
python scraper.py

### 5. Clean the data
python cleaner.py

### 6. Run business analysis
python analysis.py

## Data Fields
Each scraped game document contains:

| Field | Description |
|---|---|
| app_id | Unique Steam application ID |
| name | Game title |
| release_date | Original release date string |
| price | Original price string |
| review_summary | Steam review label |
| release_year | Cleaned release year as integer |
| review_score | Numeric score from -4 to 5 |

## Source
Data scraped from the official Steam store: https://store.steampowered.com