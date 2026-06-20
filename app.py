from flask import Flask,request,render_template,session,send_file
import pandas as pd
from src import predict
import io
import os

app = Flask(__name__)
app.secret_key = 'precisionrx123'

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')

@app.route('/')
def index():
    return render_template('website.html',results=None)

@app.route("/downloads")
def download_file():
    print("Download route reached!")
    return send_file(
        'uploads/sample.csv',
        as_attachment=True
    )

@app.route("/upload",methods=['POST'])
def upload():
    file = request.files["file"]
    if file and file.filename.endswith('.csv'):
        df = pd.read_csv(file)
        session['data'] = df.to_json()
        return render_template('website.html',uploaded=True, filename=file.filename, results=None)
    return render_template('website.html',uploaded=False,results=None)

rlts = None
@app.route("/result",methods=['POST'])
def results():
    df = pd.read_json(io.StringIO(session['data']))
    temp_path = os.path.join(DATA_DIR, 'temp.csv')
    df.to_csv(temp_path,index=False)
    rlts = predict.predict_from_csv(temp_path)
    session['results'] = rlts.to_json()
    print(rlts)
    print(predict.lr.classes_)
    results_list = []
    for i,row in rlts.iterrows():
        results_list.append({
            'sample_id' : f'Sample {i+1}',
            'predicted_class' : row['Predicted Class'],
            'sensitive_pct' : row['Sensitive %'],
            'intermediate_pct': row['Intermediate %'],
            'resistant_pct': row['Resistant %']
        })

        

    return render_template('website.html', results=results_list, uploaded=True)


@app.route("/export")
def export_dataset():
    rlts = pd.read_json(io.StringIO(session['results']))
    results_path = os.path.join(DATA_DIR, 'results.csv')
    rlts.to_csv(results_path)
    return send_file(
        results_path,
        as_attachment=True
    )

    
if __name__ == '__main__':
    app.run(debug=True)