# import pickle
# from flask import Flask, request, render_template
# import numpy as np
# import pandas as pd

# app = Flask(__name__)

# # Load model and scaler
# with open("ncd_model.pkl", "rb") as model_file:
#     model = pickle.load(model_file)

# with open("scaler.pkl", "rb") as scaler_file:
#     scaler = pickle.load(scaler_file)


# @app.route('/')
# def home():
#     return render_template('index.html')


# @app.route('/predict', methods=['POST'])
# def predict():
#     try:
#         # Collect form values
#         age = float(request.form["Age"])
#         weight = float(request.form["weight"])
#         height = float(request.form["height"])
#         MBF = float(request.form["MBF"])
#         TBW = float(request.form["TBW"])
#         PBF = float(request.form["PBF"])
#         BMI = float(request.form["BMI"])
#         VFA = float(request.form["VFA"])
#         WHR = float(request.form["WHR"])
#         gender = int(request.form["gender"])   # already 0 or 1 from dropdown

#         # Arrange values into DataFrame
#         input_data = pd.DataFrame([{
#             "age": age,
#             "weight": weight,
#             "height": height,
#             "gender": gender,
#             "MBF": MBF,
#             "TBW": TBW,
#             "PBF": PBF,
#             "BMI": BMI,
#             "VFA": VFA,
#             "WHR": WHR
#         }])

#         # Scale inputs
#         scaled_input = scaler.transform(input_data)

#         # Predict
#         prediction = model.predict(scaled_input)

#         # Convert prediction to label
#         result = "NCD person" if prediction[0] == 1 else "Not a NCD person"

#         return render_template(
#             'index.html',
#             predict_text=f"Prediction: {result}"
#         )

#     except Exception as e:
#         return render_template(
#             'index.html',
#             predict_text=f"Error: {str(e)}"
#         )


# if __name__ == '__main__':
#     app.run(debug=True)
