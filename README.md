# News Headline Topic Analysis (NLP)

## 1. Project Title
News Headline Topic Analysis (NLP)

## 2. Project Overview
This project analyzes a news dataset to extract meaningful patterns from headlines using NLP. It cleans and tokenizes headline text, computes keyword frequencies, summarizes distributions by category and source, tracks daily publication volume, and generates a dashboard-style set of visualizations (including a word cloud).

## 3. Objectives
- Extract the most frequent headline keywords after NLP preprocessing.
- Analyze how articles are distributed across categories and sources.
- Track daily article volume trends across the dataset date range.
- Present all charts in a single, readable dashboard layout.

## 4. Tech Stack
- Python
- pandas (data loading + aggregations)
- NLTK (tokenization + English stopword removal)
- Matplotlib (plots + dashboard)
- wordcloud (word cloud visualization)

## 5. Dataset Description
The project uses `data/news.csv`. Expected columns:

| Column | Description |
|---|---|
| `News_ID` | Unique identifier for the news item. |
| `Headline` | Raw news headline text (the main input for NLP cleaning). |
| `Category` | News category label used for category distribution analysis. |
| `Source` | Publisher/source name used to find the most active source. |
| `Published_Date` | Publication date (parsed to datetime for daily trend analysis). |
| `Country` | Country associated with the news item. |

Derived during processing:
- `Cleaned_Headline`: a token list created from `Headline` by lowercasing, stripping punctuation, tokenizing, and removing English stopwords.

## 6. Steps Performed
- Load the dataset from `data/news.csv`.
- Clean and preprocess each `Headline` into token lists (`Cleaned_Headline`).
- Flatten cleaned tokens and extract the top keywords by frequency.
- Compute:
  - Category distribution (`Category` value counts)
  - Daily article counts (`Published_Date` normalized to calendar days)
  - Most active source (`Source` value counts)
- Generate visualizations in a single dashboard window (2x2 grid):
  - Bar chart (articles per category)
  - Pie chart (category share)
  - Line chart (daily publication trend)
  - Word cloud (from cleaned tokens)

## 7. Key Insights
From a run on the provided `data/news.csv`:
- Top keywords (most frequent cleaned tokens): `amid` (35), `new` (34), `funding` (27), `mental` (26), `rules` (25), `startup` (24), `say` (23), `prices` (23), `health` (22), `services` (22).
- Most active category: `Business` with 85 articles.
- Most active source: `Al Jazeera`.
- Daily publication volume:
  - Average: 16.13 articles/day
  - Peak: 26 articles on 2026-02-27
  - Minimum: 8 articles on 2026-03-18

## 8. Visualizations
- All charts are shown together in one Matplotlib figure using a clean `2x2` subplot layout:
  - Articles per category (bar)
  - Category share (pie)
  - Daily article volume trend (line)
  - Word cloud of the most common headline tokens

## 9. 📸 Sample Output

![Dashboard](screenshots/dashboard.png)

### Bar Chart
![Bar Chart](screenshots/bar_graph.png)

### Pie Chart
![Pie Chart](screenshots/pie_chart.png)

### Line Chart
![Line Chart](screenshots/line_graph.png)

### Word Cloud
![Word Cloud](screenshots/word_cloud.png)

## 10. How to Run the Project
1. Open a terminal in the project root:
   - `cd d:\\Internships\\SYSTech Solutions\\Project 3\\news_nlp_project`
2. Create and activate a virtual environment (recommended):
   - `python -m venv venv`
   - `venv\\Scripts\\activate`
3. Install dependencies:
   - `pip install pandas matplotlib wordcloud nltk`
4. Run the project:
   - `python main.py`

Note:
- NLTK stopwords/tokenization resources are downloaded automatically on the first run if missing.

