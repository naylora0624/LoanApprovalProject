# This code will call the FastAPI app
# and send a sample loan application
# to test the endpoint.

from fastapi import FastAPI, UploadFile, File, HTTPException
import joblib
import pandas as pd
from api.schema import LoanApplication
from io import BytesIO


# create the app
app = FastAPI(
    title = 'Loan Approval Prediction API',
    version = '1.0'
)

# Load the model
model = joblib.load('best_loan_approval_model.pkl')


@app.get('/')
def home():
    return {'message': 'Loan Approval Prediction API is running!'}


# Define the prediction endpoint for single application JSON input
@app.post('/predict')
def predict(application: LoanApplication):
    # convert input to dataframe
    input_df = pd.DataFrame([application.model_dump()])

    # make the prediction
    prediction = model.predict(input_df)[0]

    # predict probability (if available)
    if hasattr(model, 'predict_proba'):
        probability = model.predict_proba(input_df)[0][1]
    else:
        probability = None

    # return the result
    return {
        'loan_approval': bool(prediction),
        'approval_probability': probability
    }


# Define the prediction endpoint for batch CSV file input
@app.post('/predict_csv')
async def predict_csv(file: UploadFile = File(...)):
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail='Please upload a CSV file.')
    
    # read the uploaded file
    contents = await file.read()
    input_df = pd.read_csv(BytesIO(contents))

    # ensure the input dataframe has the correct columns
    required_columns = LoanApplication.model_fields.keys()
    missing = [col for col in required_columns if col not in input_df.columns]
    if missing:
        raise HTTPException(status_code=400, detail=f'Missing columns in input CSV: {missing}')
    
    # make the predictions
    preds = model.predict(input_df)

    # predict probabilities (if available)
    if hasattr(model, 'predict_proba'):
        probs = model.predict_proba(input_df)[:, 1]
    else:
        probs = [None] * len(preds)
    
    # prepare the results
    input_df['prediction'] = preds
    input_df['approval_probability'] = probs

    # return the results as a list of dicts
    return input_df.to_dict(orient='records')