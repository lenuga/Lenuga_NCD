# import pickle
# from flask import Flask, request, render_template
# import numpy as np

# app = Flask(__name__)

# # Load your binary classification model
# model = pickle.load(open('ncd_model.pkl', 'rb'))


# @app.route('/')
# def home():
#     return render_template('index.html')


# @app.route('/predict', methods=['POST'])
# def predict():

#     # Collect inputs from frontend
#     age = float(request.form["Age"])
#     weight = float(request.form["weight"])
#     height = float(request.form["height"])
#     gender = int(request.form["gender"])   # male=0, female=1
#     MBF = float(request.form["MBF"])
#     TBW = float(request.form["TBW"])
#     PBF = float(request.form["PBF"])
#     BMI = float(request.form["BMI"])
#     VFA = float(request.form["VFA"])
#     WHR = float(request.form["WHR"])
     

#     # Create input array in correct order
#     input_values = np.array([[age, weight, height, gender,
#                               MBF, TBW, PBF, BMI, VFA, WHR]])

#     # Make prediction
#     prediction = model.predict(input_values)[0]

#     # Map prediction to text
#     result = "NCD person" if prediction == 1 else "Not a NCD person"

#     return render_template("index.html", predict_text=f"Prediction Result: {result}")


# if __name__ == '__main__':
#     app.run(debug=True)

import pickle
import numpy as np
from flask import Flask, request, render_template

app = Flask(__name__)

# Load ML model
with open("ncd_model.pkl", "rb") as f:
    model = pickle.load(f)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Collect inputs
        age = float(request.form["Age"])
        weight = float(request.form["weight"])
        height = float(request.form["height"])
        gender = int(request.form["gender"])
        MBF = float(request.form["MBF"])
        TBW = float(request.form["TBW"])
        PBF = float(request.form["PBF"])
        BMI = float(request.form["BMI"])
        VFA = float(request.form["VFA"])
        WHR = float(request.form["WHR"])

        # Prepare input array
        input_values = np.array([[age, weight, height, gender,
                                  MBF, TBW, PBF, BMI, VFA, WHR]])

        # Predict
        prediction = model.predict(input_values)[0]

        # Conditional rendering
        if prediction == 1:
            return render_template("ncd.html")
        else:
            return render_template("healthy.html")

    except Exception as e:
        return render_template("index.html",
                               predict_text="❌ Invalid input. Please enter valid numbers.")


if __name__ == "__main__":
    app.run(debug=True)
