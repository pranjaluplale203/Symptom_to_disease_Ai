from flask import Flask , render_template,request
import joblib
from pickle import load

model = joblib.load("diseaseModel.joblib")


with open ("mapping.txt","rb")as myfile:
    mappingDict = load(myfile)
app = Flask(__name__)

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/predict")
def predict():
    symptom = request.form.get("symptom")
    symptomNumber = mappingDict["symptoms"].get(symptom)
    if symptomNumber==None:
        return{"prediction":"not found"}
    p=int(model.predict([[symptomNumber]])[0])
    disease = ""
    for key in mappingDict["diseases"].keys():
        
        if mappingDict["diseases"][key]==p:
            disease=key


    return{"ans":disease}

        
