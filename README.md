# 📊 CORD-19 Data Explorer

An interactive data analysis and visualization project built with **Python**, **pandas**, **matplotlib**, **seaborn**, and **Streamlit**.  
This project uses the **CORD-19 Research Challenge** dataset (metadata) from Kaggle and provides insights into COVID-19 research papers.

---

## 🚀 Features

- **Data Cleaning**
  - Handles missing values
  - Converts publication dates to datetime
  - Adds new columns (e.g., abstract word count)

- **Analysis & Visualizations**
  - Publications by year (bar chart)
  - Top 10 journals publishing COVID-19 research
  - Most frequent words in paper titles (table + word cloud)
  - Distribution of papers by source

- **Interactive Streamlit App**
  - Year range filter (slider)
  - Displays visualizations dynamically
  - Data table of filtered publications

- **Documentation**
  - Jupyter notebook for exploration
  - Reflection report

---

## 📂 Project Structure

```
Frameworks_Assignment/
├── cord19_app.py           # Main Streamlit application
├── metadata_sample.csv     # Sample dataset (subset of CORD-19 metadata)
├── requirements.txt        # Dependencies
├── README.md               # Project documentation
│
├── notebooks/
│   └── exploration.ipynb   # Jupyter exploration notebook
│
├── docs/
│   └── report.md           # Reflection & findings
│
└── visuals/                # Screenshots of visualizations
    ├── Distributions_By_Source.png
    ├── Publications_By_Year.png
    └── Top_Journals.png
    └── WordCloud.png
```

---

## ⚙️ Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/Kichy01/Frameworks_Assignment.git
cd Frameworks_Assignment
```

### 2. (Optional) Create a Virtual Environment
```bash
python -m venv venv
# Activate environment
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 📊 Dataset

- Source: [CORD-19 Research Challenge on Kaggle](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)  
- File used: **metadata.csv** (but we work with a smaller `metadata_sample.csv` for performance).  
- Place the dataset in the project root directory as `metadata_sample.csv`.

---

## ▶️ Running the Project

### Run the Streamlit App
```bash
streamlit run cord19_app.py
```

This will start a local server at [http://localhost:8501](http://localhost:8501).

---

## 📒 Jupyter Notebook

For data exploration, open the notebook:
```bash
jupyter notebook notebooks/exploration.ipynb
```

---

## 📝 Reflection

- COVID-19 related research publications spiked during 2020–2021.  
- Preprint servers like **medRxiv** and **bioRxiv** contributed significantly.  
- Title word frequency analysis highlights recurring themes.  
- Building this project provided hands-on experience with **pandas, data visualization, and Streamlit**.

---

## 🧰 Tools & Libraries

- Python 3.7+  
- [pandas](https://pandas.pydata.org/) → data manipulation  
- [matplotlib](https://matplotlib.org/) & [seaborn](https://seaborn.pydata.org/) → visualization  
- [Streamlit](https://streamlit.io/) → interactive dashboard  
- [wordcloud](https://github.com/amueller/word_cloud) → word cloud generation  
- Jupyter Notebook (optional)  

---

## 📸 Screenshots

### Distribution by Source
![Distribution by Source](visuals/Distributions_By_Source.png)

### Publications by Year
![Publications by Year](visuals/Publications_By_Year.png)

### Top Journals
![Top Journals](visuals/Top_Journals.png)

### Word Cloud of Titles
![Word Cloud](visuals/WordCloud.png)


---

## 👨‍💻 Author

- **Emanuel Kichinda**  
- GitHub: [@Kichy01](https://github.com/Kichy01)

---

## 📜 License

This project is for educational purposes (Python Frameworks Assignment).
