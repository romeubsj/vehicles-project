from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(
    page_title="Used Car Listings Explorer",
    page_icon="🚗",
    layout="wide",
)

DATA_PATH = Path(__file__).resolve().parent / "vehicles_us.csv"


@st.cache_data
def load_data(path: Path) -> pd.DataFrame:
    """Load the vehicle dataset and normalize numeric columns."""
    data = pd.read_csv(path)

    numeric_columns = [
        "price",
        "odometer",
        "model_year",
        "cylinders",
        "days_listed",
    ]
    for column in numeric_columns:
        if column in data.columns:
            data[column] = pd.to_numeric(data[column], errors="coerce")

    return data


st.title("Used Car Listings Explorer")
st.write(
    "Explore used-car listing prices, mileage, vehicle types, and conditions "
    "through interactive charts."
)

if not DATA_PATH.exists():
    st.error("Dataset not found. Make sure vehicles_us.csv is in the project root.")
    st.stop()

try:
    car_data = load_data(DATA_PATH)
except (OSError, pd.errors.ParserError, UnicodeDecodeError) as error:
    st.error(f"Could not load the dataset: {error}")
    st.stop()

required_columns = {"price", "odometer"}
missing_columns = required_columns.difference(car_data.columns)
if missing_columns:
    st.error(
        f"The dataset is missing required columns: {', '.join(sorted(missing_columns))}"
    )
    st.stop()

st.sidebar.header("Filters")
filtered_data = car_data.copy()

# Represent missing categories explicitly so selecting all values does not
# silently remove records with missing vehicle type or condition.
if "type" in filtered_data.columns:
    type_values = filtered_data["type"].fillna("Unknown / missing").astype(str)
    vehicle_types = sorted(type_values.unique())
    selected_types = st.sidebar.multiselect(
        "Vehicle type",
        options=vehicle_types,
        default=vehicle_types,
    )
    filtered_data = filtered_data[type_values.isin(selected_types)]

if "condition" in filtered_data.columns:
    condition_values = (
        filtered_data["condition"].fillna("Unknown / missing").astype(str)
    )
    conditions = sorted(condition_values.unique())
    selected_conditions = st.sidebar.multiselect(
        "Vehicle condition",
        options=conditions,
        default=conditions,
    )
    filtered_data = filtered_data[condition_values.isin(selected_conditions)]

# Let users narrow the listings by advertised price.
valid_prices = filtered_data["price"].dropna()
if not valid_prices.empty:
    price_min = int(valid_prices.min())
    price_max = int(valid_prices.max())

    if price_min < price_max:
        price_step = max(100, (price_max - price_min) // 100)
        selected_price_range = st.sidebar.slider(
            "Listing price (USD)",
            min_value=price_min,
            max_value=price_max,
            value=(price_min, price_max),
            step=price_step,
        )
        filtered_data = filtered_data[
            filtered_data["price"].between(
                selected_price_range[0], selected_price_range[1]
            )
        ]

if filtered_data.empty:
    st.warning(
        "No listings match the selected filters. Adjust the filters in the sidebar."
    )
    st.stop()

priced_data = filtered_data.dropna(subset=["price"])
mileage_data = filtered_data.dropna(subset=["odometer"])
scatter_data = filtered_data.dropna(subset=["price", "odometer"])

median_price = priced_data["price"].median()
median_mileage = mileage_data["odometer"].median()

metric_1, metric_2, metric_3 = st.columns(3)
metric_1.metric("Listings matching filters", f"{len(filtered_data):,}")
metric_2.metric(
    "Median listing price",
    f"$" + f"{median_price:,.0f}" if pd.notna(median_price) else "N/A",
)
metric_3.metric(
    "Median mileage",
    f"{median_mileage:,.0f} mi" if pd.notna(median_mileage) else "N/A",
)

st.divider()

chart_left, chart_right = st.columns(2)

with chart_left:
    st.subheader("Mileage distribution")
    if mileage_data.empty:
        st.info("There are no mileage values for the selected filters.")
    else:
        fig_histogram = px.histogram(
            mileage_data,
            x="odometer",
            nbins=40,
            labels={"odometer": "Mileage (miles)", "count": "Number of listings"},
            title="How mileage is distributed across listings",
        )
        fig_histogram.update_layout(
            xaxis_title="Mileage (miles)",
            yaxis_title="Number of listings",
            bargap=0.08,
        )
        st.plotly_chart(fig_histogram, use_container_width=True)

with chart_right:
    st.subheader("Mileage versus listing price")
    if scatter_data.empty:
        st.info("There are not enough price and mileage values to draw this chart.")
    else:
        scatter_options = {
            "x": "odometer",
            "y": "price",
            "labels": {
                "odometer": "Mileage (miles)",
                "price": "Listing price (USD)",
                "type": "Vehicle type",
            },
            "hover_data": [
                column
                for column in ["model", "condition", "model_year"]
                if column in scatter_data.columns
            ],
            "title": "Explore the relationship between mileage and price",
        }

        if "type" in scatter_data.columns:
            plot_data = scatter_data.copy()
            plot_data["type"] = plot_data["type"].fillna("Unknown / missing")
            fig_scatter = px.scatter(plot_data, color="type", **scatter_options)
        else:
            fig_scatter = px.scatter(scatter_data, **scatter_options)

        fig_scatter.update_layout(
            xaxis_title="Mileage (miles)",
            yaxis_title="Listing price (USD)",
            legend_title="Vehicle type",
        )
        st.plotly_chart(fig_scatter, use_container_width=True)

if "type" in priced_data.columns and not priced_data.empty:
    st.subheader("Median listing price by vehicle type")
    price_by_type = priced_data.assign(
        vehicle_type=priced_data["type"].fillna("Unknown / missing").astype(str)
    ).groupby("vehicle_type", as_index=False)["price"].median()
    price_by_type = price_by_type.sort_values("price", ascending=False)

    fig_type_price = px.bar(
        price_by_type,
        x="vehicle_type",
        y="price",
        labels={
            "vehicle_type": "Vehicle type",
            "price": "Median listing price (USD)",
        },
        title="Compare median advertised prices across vehicle types",
    )
    fig_type_price.update_layout(
        xaxis_title="Vehicle type",
        yaxis_title="Median listing price (USD)",
    )
    st.plotly_chart(fig_type_price, use_container_width=True)

with st.expander("Preview filtered data"):
    st.caption(
        "The table previews up to 100 filtered records. Charts omit records that "
        "lack values for the fields required by each visualization."
    )
    st.dataframe(filtered_data.head(100), use_container_width=True)

st.download_button(
    label="Download filtered data (CSV)",
    data=filtered_data.to_csv(index=False).encode("utf-8"),
    file_name="filtered_vehicle_listings.csv",
    mime="text/csv",
)

st.caption(
    "This app supports exploratory analysis. A relationship shown in a chart does not "
    "by itself establish causation."
)
