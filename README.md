# 📊 Amazon Electronics Scraper & Analytics Dashboard

An end-to-end data engineering and analytics solution that scrapes laptop data from Amazon, cleans and processes it using Pandas, and visualizes market insights through an interactive Streamlit dashboard.

## 🚀 Features
- **Automated Web Scraping:** Uses Selenium to bypass basic anti-scraping mechanisms and extract live product details.
- **Data Cleaning & Pipeline:** Processes raw text, cleans currency formatting, handles missing values, and extracts brands using **Pandas** and **NumPy**.
- **Interactive Dashboard:** Built with **Streamlit** and **Plotly** to provide real-time business metrics, brand price comparisons, and dynamic filtering.

## 🛠️ Tech Stack
- **Language:** Python
- **Libraries:** Selenium, WebDriver-Manager, Pandas, NumPy, Streamlit, Plotly

## 📦 How to Run
1. Clone the repository.
2. Install dependencies: `python -m pip install selenium webdriver-manager pandas streamlit plotly`
3. Run the dashboard: `python -m streamlit run app.py`
