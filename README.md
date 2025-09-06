## Carbon FootPrint Prediction

## Overview

The project consist a streamlit app, which predicts the carbon footprint as per the user input details based on trained model.

## Tools Used

- Pandas
- Scikit-Learn
- Streamlit
- Pickle

## Details

A random forest model which accuracy(91%) is greater than both linear model(57%) and KNN model (33%) is used. The model is trained using the data from "Carbon Emission.csv" (source:kaggle), splitting the training and testing into 80:20 ratio and encoded the categorical data using lable encoder.The pickle library is used to transport the train model into streamlit app. The streamlit app provides the UI for  inputting the numerical values and selection of categorical values, which then is encoded using label encoder.

## Conclusion

Random Forest Regressor predicts more accurately in this particular dataset than linear model and KNN, leaving these two models far behind. Streamlit is more easy and compatible for building and deploying mini ML preojects.