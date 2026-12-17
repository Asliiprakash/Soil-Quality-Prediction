import streamlit as st
import pandas as pd
import joblib


# Page Configuration

st.set_page_config(
    page_title="Soil Quality Prediction",
    layout="wide"
)


# Load Model wala part

model = joblib.load("best_model.pkl")
columns = joblib.load("columns.pkl")


# Title wala part

st.title(" Soil Quality Prediction System")
st.write("Enter the soil parameters to predict soil quality.")

st.divider()


# Input data's Fields wala part

col1, col2, col3 = st.columns(3)

with col1:
    ID = st.number_input("ID", min_value=0, value=1)
    sand = st.number_input("Sand %", value=40.0)
    clay = st.number_input("Clay %", value=30.0)
    silt = st.number_input("Silt %", value=30.0)
    ph = st.number_input("pH", value=7.0)

with col2:
    ec = st.number_input("EC mS/cm", value=1.0)
    om = st.number_input("O.M. %", value=2.0)
    caco3 = st.number_input("CACO3 %", value=5.0)
    n_no3 = st.number_input("N_NO3 ppm", value=20.0)
    p = st.number_input("P ppm", value=15.0)
    k = st.number_input("K ppm", value=150.0)

with col3:
    mg = st.number_input("Mg ppm", value=120.0)
    fe = st.number_input("Fe ppm", value=5.0)
    zn = st.number_input("Zn ppm", value=1.0)
    mn = st.number_input("Mn ppm", value=2.0)
    cu = st.number_input("Cu ppm", value=0.5)
    b = st.number_input("B ppm", value=0.5)

st.divider()


# Prediction btn part


if st.button(" Predict Soil Quality", use_container_width=True):

    input_data = pd.DataFrame([[
        ID,
        sand,
        clay,
        silt,
        ph,
        ec,
        om,
        caco3,
        n_no3,
        p,
        k,
        mg,
        fe,
        zn,
        mn,
        cu,
        b
    ]], columns=columns)

    prediction = int(model.predict(input_data)[0])

    # mpping wala part
    soil_quality = {
        0: "Bad",
        1: "Moderate",
        2: "Good"
    }

    quality = soil_quality.get(prediction, "Unknown")

    st.subheader(" Prediction Result")

    if quality == "Good":

        st.success(" Soil Quality : GOOD")

        st.markdown("""
### Soil Condition
- Rich in nutrients
- High fertility
- Excellent water holding capacity
- Suitable for most crops
""")

        st.subheader(" Recommended Crops")

        st.markdown("""
-  Rice
-  Wheat
-  Maize
-  Cotton
-  Soybean
-  Mustard
-  Sugarcane
""")

    elif quality == "Moderate":

        st.warning(" Soil Quality : MODERATE")

        st.markdown("""
### Soil Condition
- Medium fertility
- Requires fertilizers
- Suitable for seasonal crops
""")

        st.subheader(" Recommended Crops")

        st.markdown("""
-  Groundnut
-  Sunflower
-  Potato
-  Pulses
-  Barley
-  Millet
""")

    elif quality == "Bad":

        st.error(" Soil Quality : BAD")

        st.markdown("""
### Soil Condition
- Low fertility
- Nutrient deficient
- Soil improvement required
""")

        st.subheader(" Recommended Crops")

        st.markdown("""
-  Green Gram
-  Cowpe
-  Horse Gram
-  Fodder Grass
""")

        st.subheader(" Suggestions")

        st.markdown("""
- Add Organic Compost
- Apply Balanced NPK Fertilizer
- Improve Irrigation
- Maintain pH between 6.5 and 7.5
""")

    else:
        st.info(f"Predicted Value: {prediction}")
        