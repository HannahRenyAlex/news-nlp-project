"""
Generate a synthetic but realistic news dataset and save to data/news.csv.
Run from project root: python scripts/generate_news_dataset.py
"""

from __future__ import annotations

import random
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

CATEGORIES = [
    "Politics",
    "Sports",
    "Technology",
    "Business",
    "Health",
    "Entertainment",
]
SOURCES = ["BBC", "CNN", "Reuters", "Al Jazeera", "NDTV", "Times of India"]
COUNTRIES = ["USA", "India", "UK", "Qatar"]

HEADLINE_TEMPLATES: dict[str, list[str]] = {
    "Politics": [
        "{leader} Meets {official} to Discuss {topic}",
        "Parliament Debates {topic} Amid {tension}",
        "{country} Announces New Policy on {topic}",
        "Opposition Slams Government Over {topic}",
        "Election Commission Sets Date for {region} Polls",
        "Senate Panel Approves {topic} Bill After Late Amendments",
        "Foreign Ministers Hold Talks on {topic} in {city}",
        "Protests Erupt in {region} Over {topic}",
        "Coalition Talks Stall as Parties Clash on {topic}",
        "UN Envoy Urges Restraint as {region} Tensions Rise",
    ],
    "Sports": [
        "{team} Edges {rival} in Last-Minute {sport} Thriller",
        "{athlete} Sets Personal Best in {event}",
        "Coach Defends Tactics After {team} Loss in {tournament}",
        "{country} Qualifies for {tournament} Semifinals",
        "Injury Rules {athlete} Out of {tournament}",
        "{team} Signs Star Forward Ahead of {tournament}",
        "VAR Controversy Dominates Post-Match Talk After {sport} Clash",
        "Young Prospect Shines as {team} Cruises to Victory",
        "Olympic Committee Reviews {sport} Qualification Rules",
        "Fans Pack Stadium as {team} Hosts {rival} in Derby",
    ],
    "Technology": [
        "{firm} Unveils New {product} With Focus on {tech}",
        "Regulators Probe {firm} Over Data Practices in {region}",
        "Cyberattack Targets {sector} Firms; Experts Warn of {threat}",
        "Open-Source {tech} Tool Gains Traction Among Developers",
        "{firm} Cuts Jobs as {sector} Demand Softens",
        "Chip Shortage Eases as {firm} Ramps {product} Production",
        "AI Startup Raises Funding to Scale {tech} Platform",
        "EU Draft Rules Would Tighten Oversight of {tech}",
        "Cloud Outage Disrupts Services for {sector} Customers",
        "Researchers Demo Breakthrough in {tech} Efficiency",
    ],
    "Business": [
        "{firm} Beats Earnings Estimates on Strong {sector} Sales",
        "Central Bank Holds Rates Steady Amid {topic} Concerns",
        "{firm} and {rival} Explore Merger Talks, Sources Say",
        "Oil Prices {move} After {region} Supply Update",
        "Retailers Brace for Slower {season} Amid {topic}",
        "Startup Valuation Cut as {sector} Investors Turn Cautious",
        "Exports Rise as {region} Demand for {good} Picks Up",
        "CEO Steps Down; Board Names Interim Leader at {firm}",
        "Inflation Data Shows {topic} Easing in {region}",
        "Airline Adds Routes as {sector} Travel Rebounds",
    ],
    "Health": [
        "Study Links {factor} to {outcome}, Researchers Say",
        "Hospitals See Surge in {condition} Cases in {region}",
        "WHO Updates Guidance on {topic} for {audience}",
        "New Trial Shows Promise for {treatment} in {condition}",
        "Health Ministry Launches Campaign on {topic}",
        "Experts Debate Benefits of {treatment} After New Data",
        "Shortage of {item} Strains Clinics in {region}",
        "Pediatricians Urge Parents to Prioritize {topic}",
        "Mental Health Services Expand as {topic} Awareness Grows",
        "Flu Season Arrives Early; Officials Urge {topic}",
    ],
    "Entertainment": [
        "{star} Leads Cast in {genre} Film Premiering This Month",
        "Streaming Service Orders Second Season of Hit {genre} Series",
        "Award Show Honors {genre} Standouts Amid {topic} Buzz",
        "Music Festival Announces Lineup Headlined by {star}",
        "Box Office: {genre} Release Tops Charts in Opening Weekend",
        "Studio Delays {genre} Blockbuster Citing Post-Production Work",
        "Documentary on {topic} Draws Praise at Film Festival",
        "Celebrity Couple Sparks Rumors After {event}",
        "Broadway Revival of Classic {genre} Opens to Strong Reviews",
        "Podcast Network Signs Exclusive Deal With {star}",
    ],
}

SLOTS: dict[str, dict[str, list[str]]] = {
    "Politics": {
        "leader": [
            "Prime Minister",
            "President",
            "Chancellor",
            "Foreign Secretary",
            "Defense Minister",
        ],
        "official": [
            "Counterparts",
            "Allies",
            "EU Leaders",
            "Regional Governors",
            "Security Chiefs",
        ],
        "topic": [
            "Trade",
            "Border Security",
            "Climate Targets",
            "Energy Prices",
            "Electoral Reform",
            "Defense Spending",
            "Immigration",
            "Healthcare Funding",
        ],
        "tension": [
            "Partisan Divisions",
            "Public Outcry",
            "Budget Deadlock",
            "Coalition Friction",
        ],
        "country": ["Nation", "Government", "Cabinet", "White House", "Downing Street"],
        "region": ["State", "Province", "Capital Region", "Northern Districts", "Key States"],
        "city": ["Geneva", "Brussels", "New York", "Doha", "New Delhi"],
    },
    "Sports": {
        "team": [
            "City United",
            "Royal Athletico",
            "Northern Stars",
            "Coastal FC",
            "Capital Rangers",
            "Metro Lions",
        ],
        "rival": [
            "Old Town",
            "Riverside",
            "Eastern Eagles",
            "Western Wolves",
            "Harbor City",
        ],
        "sport": ["Football", "Cricket", "Basketball", "Hockey", "Rugby"],
        "athlete": [
            "Star Striker",
            "Top Batter",
            "Veteran Keeper",
            "Olympic Sprinter",
            "World No. 3",
        ],
        "event": [
            "the 100m Final",
            "the Marathon",
            "the High Jump",
            "the Freestyle Final",
            "Qualifying Heats",
        ],
        "tournament": [
            "World Cup",
            "Asia Cup",
            "Champions League",
            "Grand Slam",
            "Test Series",
        ],
        "country": ["Hosts", "Defending Champions", "Underdogs", "Top Seeds"],
    },
    "Technology": {
        "firm": [
            "TechNova",
            "CloudAxis",
            "Silicon Ridge",
            "DataForge",
            "NeuralWorks",
            "ByteStream",
        ],
        "product": ["Laptop Line", "Smartphone", "Wearable", "Enterprise Suite", "GPU Line"],
        "tech": [
            "On-Device AI",
            "Quantum Research",
            "Edge Computing",
            "Privacy Tools",
            "Generative Models",
        ],
        "region": ["EU Markets", "North America", "South Asia", "the Gulf", "UK Operations"],
        "sector": ["Healthcare", "Finance", "Retail", "Logistics", "Energy"],
        "threat": [
            "Ransomware",
            "Supply Chain Risk",
            "Phishing Waves",
            "Zero-Day Exploits",
        ],
    },
    "Business": {
        "firm": [
            "Summit Holdings",
            "Pacific Retail",
            "Atlas Motors",
            "Meridian Bank",
            "Horizon Airlines",
        ],
        "rival": [
            "Rival Group",
            "Competitor Inc",
            "Partner Corp",
            "Legacy Brands",
        ],
        "sector": ["Cloud", "Consumer", "Auto", "Banking", "Aviation"],
        "topic": [
            "Inflation",
            "Labor Costs",
            "Rate Hikes",
            "Currency Swings",
            "Demand Slowdown",
        ],
        "move": ["Climb", "Slip", "Hold Steady", "Swing Wildly"],
        "region": ["OPEC+", "Key Hubs", "Asian Ports", "US Inventories"],
        "good": ["Electronics", "Textiles", "Machinery", "Pharma"],
        "season": ["Holiday", "Back-to-School", "Monsoon", "Summer"],
    },
    "Health": {
        "factor": [
            "Sleep Patterns",
            "Ultra-Processed Foods",
            "Air Pollution",
            "Sedentary Habits",
        ],
        "outcome": [
            "Heart Risk Markers",
            "Long-Term Metabolic Health",
            "Cognitive Decline",
            "Recovery Times",
        ],
        "region": ["Urban Centers", "Coastal States", "Northern Districts", "Tier-2 Cities"],
        "topic": [
            "Vaccination",
            "Screening",
            "Mental Wellness",
            "Antibiotic Use",
            "Hydration",
        ],
        "audience": ["Travelers", "Seniors", "Children", "Healthcare Workers"],
        "treatment": ["mRNA Boosters", "New Antivirals", "Targeted Therapy"],
        "condition": ["Respiratory Illness", "Diabetes", "Hypertension"],
        "item": ["Key Medicines", "Pediatric Beds", "Diagnostic Kits"],
    },
    "Entertainment": {
        "star": [
            "A Rising Indie Actor",
            "A Chart-Topping Singer",
            "An Award-Winning Director",
            "A Veteran Performer",
        ],
        "genre": ["Thriller", "Period Drama", "Sci-Fi", "Rom-Com", "Crime"],
        "topic": [
            "Climate Activism",
            "Sports Corruption",
            "Tech Ethics",
            "Migration Stories",
        ],
        "event": [
            "Red Carpet Appearance",
            "Charity Gala",
            "Premiere Afterparty",
        ],
    },
}


def _fill_template(category: str, template: str) -> str:
    slots = SLOTS[category]
    headline = template
    for key, options in slots.items():
        placeholder = "{" + key + "}"
        if placeholder in headline:
            headline = headline.replace(placeholder, random.choice(options), 1)
    return headline


def generate_headline(category: str) -> str:
    template = random.choice(HEADLINE_TEMPLATES[category])
    return _fill_template(category, template)


def random_published_dates(n: int, seed: int | None = 42) -> list[date]:
    rng = random.Random(seed)
    today = date.today()
    start = today - timedelta(days=30)
    delta_days = (today - start).days
    return [start + timedelta(days=rng.randint(0, delta_days)) for _ in range(n)]


def main() -> None:
    project_root = Path(__file__).resolve().parent.parent
    data_dir = project_root / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    out_path = data_dir / "news.csv"

    rng = random.Random(42)
    n = 500
    dates = random_published_dates(n, seed=42)

    rows: list[dict] = []
    for i in range(1, n + 1):
        category = rng.choice(CATEGORIES)
        rows.append(
            {
                "News_ID": i,
                "Headline": generate_headline(category),
                "Category": category,
                "Source": rng.choice(SOURCES),
                "Published_Date": dates[i - 1].isoformat(),
                "Country": rng.choice(COUNTRIES),
            }
        )

    df = pd.DataFrame(rows)
    df.to_csv(out_path, index=False)
    print(f"Wrote {len(df)} rows to {out_path}")


if __name__ == "__main__":
    main()
