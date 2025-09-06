import streamlit as st
import pickle
from sklearn.preprocessing import LabelEncoder


with open('randomforestdata.pkl', 'rb') as f:
    model = pickle.load(f)


bodytype = ['overweight','obese', 'underweight' ,'normal']
sex = ['female' ,'male']
diet = ['pescatarian', 'vegetarian' ,'omnivore' ,'vegan']
howoftenshower = ['daily' ,'less frequently' ,'more frequently' ,'twice a day']
heatingenergysource = ['coal' ,'natural gas' ,'wood', 'electricity']
transport = ['public' ,'walk/bicycle' ,'private']
vehicletype = ['nan' ,  'petrol', 'diesel' ,'hybrid' ,'lpg', 'electric']
socialactivity = ['often', 'never', 'sometimes']
frequencyoftravelingbyair = ['frequently' ,'rarely' ,'never', 'very frequently']
wastebagsize = ['large', 'extra large', 'small' ,'medium']
energyefficiency = ['No' ,'Sometimes' ,'Yes']
recycling=['Metal' ,'Paper, Plastic, Glass, Metal' ,'Paper' 'Paper, Glass, Metal', '',
 'Paper, Plastic, Glass', 'Glass' 'Paper, Plastic' ,'Plastic',
 'Plastic, Glass, Metal' ,'Paper, Plastic, Metal', 'Paper, Glass',
 'Paper, Metal', 'Glass, Metal' 'Plastic, Glass' ,'Plastic, Metal']
cooking_with=['Stove, Oven' ,'Stove, Microwave', 'Oven, Microwave',
 'Microwave, Grill, Airfryer', 'Oven' ,'Stove, Oven, Microwave',
 'Grill, Airfryer', 'Stove', 'Stove, Oven, Microwave, Grill, Airfryer',
 'Oven, Microwave, Grill, Airfryer', 'Stove, Grill, Airfryer',
 'Oven, Grill, Airfryer', 'Microwave' ,'Stove, Oven, Grill, Airfryer',
 'Stove, Microwave, Grill, Airfryer' ,'']
st.set_page_config(
    page_title="Carbon Footprint Predictor", 
    layout="wide",  
)
st.markdown(
    """
    <style>
    .stApp {
        background-color: #D3D3D3;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("Carbon Footprint Prediction App")

st.markdown("This app predicts your **carbon footprint** based on your inputs.")



st.markdown(
    """
    <style>
    .stButton>button {background-color: #28B463; color: white; border-radius:10px; font-size:16px;}
    </style>
    """,
    unsafe_allow_html=True
)

col1, col2,col3 = st.columns(3)

with col1:
    


# Streamlit inputs
    ibodytype = st.selectbox("Select Body Type", bodytype)
    isex = st.selectbox("Select Your Sex", sex)
    idiet = st.selectbox("Select your Diet", diet)
    ihowoftenshower = st.selectbox("How often do you shower", howoftenshower)
    iheatingenergysource = st.selectbox("Heating Energy Source", heatingenergysource)
    itransport = st.selectbox("Transport Type", transport)
    ivehicletype = st.selectbox("Vehicle Type", vehicletype)
with col2:
    isocialactivity = st.selectbox("Social Activity", socialactivity)
    ifrequencyoftravelingbyair = st.selectbox("Air Travel Frequency", frequencyoftravelingbyair)
    iwastebagsize = st.selectbox("Waste Bag Size", wastebagsize)
    ienergyefficiency = st.selectbox("Energy Efficiency", energyefficiency)
    irecycling = st.selectbox("Recycling Habits", recycling)
    icooking_with = st.selectbox("Cooking With", cooking_with)
with col3:

    imonthlygrocerybill = st.number_input("Monthly Grocery Bill", min_value=0, step=100)
    ivehiclemonthlydistancekm = st.number_input("Vehicle Monthly Distance (km)", min_value=0, step=10)
    iwastebagweeklycount = st.number_input("Waste Bag Weekly Count", min_value=0, step=1)
    ihowlongtvpcdailyhour = st.number_input("TV/PC Daily Hours", min_value=0, step=1)
    ihowmanynewclothesmonthly = st.number_input("New Clothes Monthly", min_value=0, step=1)
    ihowlonginternetdailyhour = st.number_input("Internet Daily Hours", min_value=0, step=1)

def encode_selection(options, choice):
    le = LabelEncoder()
    le.fit(options)
    return le.transform([choice])[0]

encode_bodytype = encode_selection(bodytype, ibodytype)
encode_sex = encode_selection(sex, isex)
encode_diet = encode_selection(diet, idiet)
encode_shower = encode_selection(howoftenshower, ihowoftenshower)
encode_heating = encode_selection(heatingenergysource, iheatingenergysource)
encode_transport = encode_selection(transport, itransport)
encode_vehicle = encode_selection(vehicletype, ivehicletype)
encode_socialactivity = encode_selection(socialactivity, isocialactivity)
encode_frequencybyair = encode_selection(frequencyoftravelingbyair, ifrequencyoftravelingbyair)
encode_wastebag = encode_selection(wastebagsize, iwastebagsize)
encode_energyefficiency = encode_selection(energyefficiency, ienergyefficiency)
encode_recycling = encode_selection(recycling, irecycling)
encode_cooking_with = encode_selection(cooking_with, icooking_with)

if st.button("Predict"):
    features = [
        encode_bodytype, 
        encode_sex, 
        encode_diet,
        encode_shower,
        encode_heating,
        encode_transport,
        encode_vehicle,
        encode_socialactivity,
        encode_frequencybyair, 
        encode_wastebag,
        encode_energyefficiency,
        encode_recycling,
        encode_cooking_with,
        imonthlygrocerybill,
        ivehiclemonthlydistancekm,
        iwastebagweeklycount,
        ihowlongtvpcdailyhour,
        ihowmanynewclothesmonthly,
        ihowlonginternetdailyhour
    ]
    
    prediction = model.predict([features])
    st.success(f"Predicted Output: {prediction[0]}")
