from pathlib import Path
import streamlit as st
import pandas as pd
import numpy as np

# Title of the app
st.title("Researcher Profile Page")

# Collect basic information
name = "Alaba Adewole Adebayo"
field = "Microbiology, Biotechnology, Molecular Biology"
institution = "North-West University"
focus = "Researching metagenomics of plant-soil-microbiome interaction, with implication for sustainable agroecosystems"

# Display basic profile information
st.header("Researcher Overview")
st.write(f"**Name:** {name}")
st.write(f"**Field of Research:** {field}")
st.write(f"**Institution:** {institution}")
st.write(f"**Research Focus:** {focus}")

st.image(
    "https://i1.rgstatic.net/ii/profile.image/11431281088644847-1665210323334_Q128/Alaba-Adebayo.jpg",
    caption="Alaba Adebayo (PhD Candidate)"
)
summary = "In 2018, a purposeful research aiming toward genetically engineering bacterial isolate(s) for the purpose of Biofertilization was initiated. Some potential phosphate-solubilizing strains of E. coli and Pseudomonas aeruginosa evolved from the graduate research work. Currently, understanding and exploring the molecular mechanisms behind Plant-Microbiome Interactions for agricultural/environmental sustainability, are of paramount interest."
# Add a section for publications
st.header("Publications")
# Resolve path relative to this script (works locally + on Streamlit Cloud)
BASE_DIR = Path(__file__).resolve().parent
pub_path = BASE_DIR / "Alaba Publications.csv"

st.header("Publications")

if pub_path.exists():
    publications = pd.read_csv(pub_path)
    
    if publications.empty:
        st.info("Publications file is present but contains no records.")
    else:
        st.dataframe(publications)
else:
    st.error("Publications.csv not found.")
    st.write("Files available to the app:", [p.name for p in BASE_DIR.iterdir()])


st.header("Research Output Insights")
if "Year" in publications.columns:
      year_counts = publications["Year"].value_counts().sort_index()
st.bar_chart(year_counts)

# Add STEM Data Section
st.header("Explore STEM Data")

# Generate dummy data
research_data = pd.DataFrame({
    "Experiment": ["Metagenomics", "PGP", "CLPP", "Metabolomics"],
    "h_index": [4.2, 1.5, 2.9, 3.4],
})


site_data = pd.DataFrame({
    "City": ["Johannesburg", "Kaduna", "Mafikeng", "Sydney", "Fulani"],
    "Temperature (°C)": [28, 30, 28, 25, 30],
    "Humidity (%)": [55, 60, 45, 70, 40],
})

# Tabbed view for STEM data
st.subheader("STEM Data Viewer")
data_option = st.selectbox(
    "Choose a dataset to explore", 
    ["Research Output", "Site Data"]
)

if data_option == "Research Output":
    st.write("### Research Output Data")
    st.dataframe(research_data)
    # Add widget to filter by Energy levels
    h_index_filter = st.slider("h_index", 0.0, 10.0, (0.0, 10.0))
    filtered_research = research_data[
        research_data["h_index"].between(h_index_filter[0], h_index_filter[1])
    ]
    st.write(f"Filtered Results for Energy Range {h_index_filter}:")
    st.dataframe(filtered_research)


elif data_option == "Research Site Data":
    st.write("### Weather Data")
    st.dataframe(site_data)
    # Add widgets to filter by temperature and humidity
    temp_filter = st.slider("Filter by Temperature (°C)", -10.0, 40.0, (-10.0, 40.0))
    humidity_filter = st.slider("Filter by Humidity (%)", 0, 100, (0, 100))
    filtered_weather = site_data[
        site_data["Temperature (°C)"].between(temp_filter[0], temp_filter[1]) &
        site_data["Humidity (%)"].between(humidity_filter[0], humidity_filter[1])
    ]
    st.write(f"Filtered Results for Temperature {temp_filter} and Humidity {humidity_filter}:")
    st.dataframe(filtered_weather)

# Add a contact section
st.header("Contact Information")
email = "adebayoalaba@gmail.com"
linked_in="https://www.researchgate.net/profile/Alaba-Adebayo?ev=brs_overview"
st.write(f"You can reach {name} at {email} or {linked_in}.")