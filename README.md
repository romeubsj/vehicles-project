# Vehicle Sales Data Explorer

An interactive **Streamlit** app for exploring used-car listing data. The project combines an exploratory data analysis notebook with a web app for inspecting mileage distributions and the relationship between mileage and listing price.

[**Open the live app**](https://vehicles-project-romeu.onrender.com)

## Project questions

- How is mileage distributed across the listings?
- How does mileage relate to the advertised price?
- How do these patterns vary across vehicle types and condition categories?

The scatter plot helps explore patterns in the data; it does not, by itself, establish that mileage causes a particular price.

## Features

- Interactive histogram of vehicle mileage (`odometer`).
- Interactive scatter plot of mileage versus listing price (`odometer` × `price`).
- Filters for vehicle type, condition, and listing price.
- Summary metrics for the number of matching listings, median price, and median mileage.
- Preview of filtered records.
- Exploratory analysis notebook.

## Tech stack

- **Python** — analysis and application logic
- **Pandas** — loading and working with tabular data
- **Plotly Express** — interactive charts
- **Streamlit** — web application

## Repository structure

```text
vehicles-project/
├── app.py                 # Streamlit application
├── vehicles_us.csv        # Vehicle listing dataset
├── requirements.txt       # Python dependencies
└── notebooks/
    └── EDA.ipynb          # Exploratory data analysis
```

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

The dataset includes fields such as listing price, model year, model, condition, mileage, transmission, vehicle type, posting date, and days listed. The app converts key numeric columns to numeric types and omits missing values from charts where the necessary fields are not available.

## Ideas for further development

- Add a dedicated data-quality section with missing-value summaries.
- Expand the notebook to communicate the main findings with clear, evidence-based conclusions.
- Add screenshots of the app for a quick preview on GitHub.
- Add automated checks for data loading and chart preparation.

---

This project demonstrates practical skills in exploratory data analysis and interactive data visualization.
