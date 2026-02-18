import os
from flask import Flask, jsonify, render_template, request
from src.Pipeline.predict_pipeline import Predictpipeline, CustomData
from src.Logger import logging

application = Flask(__name__)
app = application


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/health')
def health():
    model_path = os.path.join('artifacts', 'model.pkl')
    model_ready = os.path.exists(model_path)
    return jsonify({
        "status": "healthy" if model_ready else "warming-up",
        "service": "loan-approval-prediction",
        "model_loaded": model_ready
    }), 200 if model_ready else 503


@app.route('/loan_prediction', methods=['GET', 'POST'])
def predict_datapoint():
    if request.method == 'GET':
        return render_template('index.html')

    try:
        data = CustomData(
            loan_id=int(request.form.get('loan_id')),
            no_of_dependents=int(request.form.get('no_of_dependents')),
            income_annum=float(request.form.get('income_annum')),
            loan_amount=float(request.form.get('loan_amount')),
            loan_term=float(request.form.get('loan_term')),
            cibil_score=float(request.form.get('cibil_score')),
            residential_assets_value=float(request.form.get('residential_assets_value')),
            commercial_assets_value=float(request.form.get('commercial_assets_value')),
            luxury_assets_value=float(request.form.get('luxury_assets_value')),
            bank_asset_value=float(request.form.get('bank_asset_value')),
            education=request.form.get('education'),
            self_employed=request.form.get('self_employed')
        )
        pred_df = data.get_data_as_data_frame()
        predict_pipeline = Predictpipeline()
        results = predict_pipeline.predict(pred_df)
        return render_template('home.html', results=results[0])

    except Exception as e:
        logging.error(f"Prediction error: {e}")
        return render_template('index.html', error="Something went wrong. Please check your inputs.")


if __name__ == "__main__":
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
 
