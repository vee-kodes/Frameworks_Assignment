##### Frameworks_Assignment

# Analysis of the CORD-19 Research Dataset
## Project Overview
This project performs a basic analysis of the CORD-19 research dataset and builds a simple Streamlit application to display findings. The focus is on fundamental data analysis skills including data loading, cleaning, exploration, visualization, and interactive web presentation.

Original dataset used: `metadata.csv` from the [Kaggle CORD-19 Dataset](https://www.kaggle.com/datasets/allen-institute-for-ai/CORD-19-research-challenge?select=metadata.csv).  

> Note: The file `cord19_metadata_small.csv` used in this project is **not included** in the repository due to GitHub file size limits. Please download the metadata file from the Kaggle link and place it in the project directory before running the notebook or app.


## Tools Used
- Python 3.7+
- Pandas (data manipulation)
- Matplotlib / Seaborn (visualization)
- Streamlit (web application)
- Jupyter Notebook (exploration)
- VS Code (IDE)
- Git Bash (version control)


## Project Structure
```
Frameworks_Assignment/
│
├─ cord19_metadata_small.csv (dataset, not in repo)
├─ streamlit_app.py (Streamlit application)
├─ Python_Frameworks_Assignment.ipynb (Jupyter Notebook: CORD19 Analysis)
├─ README.md
└─ .gitignore
```
## Files: 
[Open Jupyter Notebook](Python_Frameworks_Assignment.ipynb)  
[Run Streamlit App](streamlit_app.py)


## How to Run

### 1. Jupyter Notebook
1. Open `Python_Frameworks_Assignment.ipynb` in Jupyter Notebook or VS Code.
2. Ensure `cord19_metadata_small.csv` is in the same folder.
3. Run each cell sequentially to perform:
   - Data loading and exploration
   - Data cleaning and preparation
   - Data analysis and visualizations

### 2. Streamlit App
1. Open a terminal in the project folder.
2. Run the app with:
```bash
streamlit run streamlit_app.py
```
3. The app will open in your default web browser.
4. Use the interactive widgets to explore publications by year and visualize the data (including a word cloud of paper titles).


## Features of the Analysis
- Loaded and explored a sampled subset of the CORD-19 metadata.
- Handled missing values in critical columns (`title`, `abstract`, `publish_time`).
- Converted publication dates to datetime and extracted publication year.
- Created visualizations:
  - Number of publications per year
  - Top journals publishing COVID-19 research
  - Word cloud of paper titles
- Built a Streamlit app with:
  - Interactive year slider
  - Display of sample data
  - Visualizations rendered dynamically


## Running Notes
- The dataset file `cord19_metadata_small.csv` must be in the same directory as `streamlit_app.py` and the notebook.
- For the word cloud, only a sample of titles is used to prevent memory issues.
- The Streamlit app loads faster by caching the dataset and filtering before plotting.


## Learning Outcomes
- Practice with real-world datasets and handling large CSV files.
- Understanding of missing data and cleaning strategies.
- Basic visualization and data exploration skills.
- Building an interactive web application using Streamlit.
- Version control with Git and GitHub.
