# Vehicle Sales Data Explorer

An interactive **Streamlit** app for exploring used-car listing data. The project combines reproducible exploratory data analysis with a web app for inspecting mileage distributions and advertised prices.

[**Open the live app**](https://vehicles-project-romeu.onrender.com)

## Project questions

- How is mileage distributed across the listings?
- How does mileage relate to the advertised price?
- How do median prices vary across vehicle types and condition categories?
- How do these patterns change when applying filters?

The charts support exploratory analysis; a relationship between two variables does not, by itself, establish causation.

## Features

- Interactive histogram of vehicle mileage (`odometer`).
- Interactive scatter plot of mileage versus listing price (`odometer` × `price`).
- Bar chart comparing median listing price by vehicle type.
- Filters for vehicle type, condition, and listing price.
- Summary metrics for matching listings, median price, and median mileage.
- Explicit handling of missing category labels in filters and charts.
- Preview and CSV download of filtered records.
- Reproducible notebook for data-quality checks, descriptive statistics, group comparisons, and correlation analysis.

## Tech stack

- **Python** — analysis and application logic
- **Pandas** — loading and working with tabular data
- **Plotly Express** — interactive charts
- **Streamlit** — web application
- **Jupyter Notebook** — exploratory analysis

## Repository structure

```text
vehicles-project/
├── app.py
├── vehicles_us.csv
├── requirements.txt
└── notebooks/
    ├── EDA.ipynb
    └── portfolio_analysis.ipynb
```

- `app.py`: Streamlit application.
- `vehicles_us.csv`: vehicle listing dataset.
- `notebooks/portfolio_analysis.ipynb`: clean, reproducible exploratory analysis.
- `notebooks/EDA.ipynb`: original exploratory notebook.

## Run locally

1. Clone the repository and move into the project directory:

   ```bash
   git clone https://github.com/romeubsj/vehicles-project.git
   cd vehicles-project
   ```

2. Create and activate a virtual environment:

   **Windows (PowerShell)**
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   **macOS / Linux**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app from the repository root:

   ```bash
   streamlit run app.py
   ```

The app expects `vehicles_us.csv` to be available in the project root.

## Data notes

The dataset includes fields such as listing price, model year, model, condition, mileage, transmission, vehicle type, posting date, and days listed. The app converts key numeric columns to numeric types and omits records with missing values from charts when the relevant fields are required.

## Related project

Explore the [Chicago Taxi Market Analysis — Zuber](https://github.com/romeubsj/zuber-chicago-analysis) for a complementary case study focused on SQL queries, web scraping, exploratory analysis, and statistical hypothesis testing.

## Further improvements

- Add a dedicated data-quality view to the app.
- Add screenshots for a quick visual preview on GitHub.
- Add automated checks for data loading and chart preparation.
- Document evidence-based findings after reviewing the notebook outputs.

---

This project demonstrates practical skills in exploratory data analysis and interactive data visualization.
