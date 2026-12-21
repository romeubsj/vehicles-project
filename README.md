# Vehicle Sales Data Explorer

An interactive **Streamlit** app for exploring used-car listing data. The project combines an exploratory data analysis notebook with a lightweight web app that lets users inspect mileage distributions and the relationship between mileage and listing price.

[**Open the live app**](https://vehicles-project-romeu.onrender.com)

## Overview

The goal is to make a vehicle-advertisement dataset easier to explore through interactive visualizations.

The current app focuses on two questions:

- How is vehicle mileage distributed across the listings?
- How does mileage relate to the advertised price?

The scatter plot helps explore patterns in the data; it does not, by itself, establish that mileage causes a particular price.

## Features

- Interactive histogram of vehicle mileage (\`odometer\`).
- Interactive scatter plot of mileage versus listing price (\`odometer\` × \`price\`).
- Exploratory analysis notebook with the project workflow.
- Web deployment using Streamlit.

## Tech stack

- **Python** — analysis and application logic
- **Pandas** — loading and working with tabular data
- **Plotly Express** — interactive charts
- **Streamlit** — web application

## Repository structure

\`\`\`text
vehicles-project/
├── app.py                 # Streamlit application
├── vehicles_us.csv        # Vehicle listing dataset
├── requirements.txt       # Python dependencies
└── notebooks/
    └── EDA.ipynb          # Exploratory data analysis
\`\`\`

## Run locally

1. Clone the repository and move into the project directory:

   \`\`\`bash
   git clone https://github.com/romeubsj/vehicles-project.git
   cd vehicles-project
   \`\`\`

2. Create and activate a virtual environment:

   **Windows (PowerShell)**
   \`\`\`powershell
   python -m venv .venv
   .venv\\Scripts\\Activate.ps1
   \`\`\`

   **macOS / Linux**
   \`\`\`bash
   python -m venv .venv
   source .venv/bin/activate
   \`\`\`

3. Install the dependencies:

   \`\`\`bash
   pip install -r requirements.txt
   \`\`\`

4. Start the app from the repository root:

   \`\`\`bash
   streamlit run app.py
   \`\`\`

The app expects \`vehicles_us.csv\` to be available in the project root.

## Next steps

- Add filters so users can focus on specific types of vehicles.
- Display summary metrics and handle missing values explicitly.
- Expand the visual analysis and document the main findings from the notebook.
- Add screenshots of the app to make the project easier to preview on GitHub.

---

This project was created as a practical exercise in exploratory data analysis and interactive data visualization.
