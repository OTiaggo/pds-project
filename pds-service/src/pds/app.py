from flask import Flask, request, request, jsonify
from pds.service import PDSService

app = Flask(__name__)
pds_service = PDSService("./model_RFC_ROC_AUC_SMOTE.pkl")

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        data_tuple = data.get('data_tuple')
        result = pds_service.predict(data_tuple)
        return jsonify({"result": [int(element) for element in result]})
    except (TypeError, ValueError) as e:
        print(e)
        return jsonify({'error': 'Invalid parameters'}), 400

if __name__ == '__main__':
    app.run(debug=True)