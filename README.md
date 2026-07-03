# Netflix Data Analysis Project

This repository contains a comprehensive data analysis of the Netflix dataset. The project explores the trends, content distribution, and various metrics of Netflix's catalog using Python, Pandas, Matplotlib, and Seaborn.

## Overview
This project was developed as part of the VOIS AICTE Major Project (VOIS_AICTE_Oct2025_MajorProject_Bhavini-Ajmera) by Bhavini Ajmera. It aims to extract actionable insights from Netflix's extensive collection of movies and TV shows. By visualizing the data, we can understand the growth of the platform, popular genres, audience focus, and the most common ratings over time.

## Key Visualizations & Insights
The main Python script (`Netflix project.py`) generates several insightful charts to answer key questions:
- **Distribution of Movies vs. TV Shows:** A line plot tracking the release of movies and TV shows over the years.
- **Top 10 Contributing Countries:** A bar chart showing the countries that produce the most Netflix content.
- **Content Proportion:** A pie chart breaking down the overall percentage of Movies versus TV Shows.
- **Genre Evolution (2010-2024):** A heatmap illustrating the evolution of the top 5 genres over the last decade.
- **Content Ratings:** A count plot displaying the top 10 content ratings.
- **Audience Focus Shift:** A stacked bar chart showing how ratings have shifted over time (2010-2024).
- **Ideal Movie Length:** A histogram showing the distribution of movie runtimes and calculating the median duration.
- **Favorite Directors:** A bar chart of the top 10 directors with the most content on Netflix.
- **Monthly Release Breakdown:** A line plot showing which months Netflix typically releases new content.
- **Most Frequent Stars:** A bar chart of the top 15 actors with the most appearances.
- **Streaming Boom (Post-2015):** An area chart visualizing exponential content growth since 2015.
- **Top 10 Genres:** A lollipop chart offering a quick glance at the most common genres platform-wide.

## Technologies Used
- **Python 3**
- **Pandas** (Data manipulation, cleaning, and preprocessing)
- **Matplotlib** & **Seaborn** (Advanced data visualization)

## Prerequisites
To run this project locally, ensure you have Python installed along with the required data science libraries:
```bash
pip install pandas matplotlib seaborn
```

## Running the Project
1. Clone this repository or download the source code.
2. Ensure the `Netflix Dataset.csv` file is correctly referenced. You may need to update the dataset path in `Netflix project.py` on line 5 to point to your local dataset path (e.g., `./Netflix Dataset.csv`).
3. Run the Python script:
   ```bash
   python "Netflix project.py"
   ```
   *Note: If the dataset file is not found at the specified path, the script includes error handling that will automatically fall back to a smaller, hardcoded dummy dataset to demonstrate the visualizations.*

## Project Structure
```text
netflix project/
│
├── Netflix_Project_Problem_Statement.docx  # Project problem statement and requirements
├── Bhavini Ajmera_Netflix Data Analysis Project PPT.pptx # Project presentation slides
│
└── netflix project/
    ├── Netflix Dataset.csv                 # The raw data used for analysis
    ├── Netflix project.py                  # The main Python script with visualization logic
    └── README.md                           # Project documentation (this file)
```

---
**Author:** Bhavini Ajmera
