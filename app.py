from flask import Flask, request, render_template
import pandas as pd
import io

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    table_html = ""
    error = ""
    if request.method == 'POST':
        if 'csv_file' in request.files and request.files['csv_file'].filename != '':
            
            file = request.files['csv_file']
            try:
                df = pd.read_csv(file)
                table_html = df.to_html(classes='table table-bordered', index=False)
            except Exception as e:
                error =f"Error reading CSV file {e}"
        
        
        elif 'dict_input' in request.form and request.form['dict_input'].strip() != '':
            try:
                user_dict = eval(request.form['dict_input'])
                df = pd.DataFrame(user_dict)
                table_html = df.to_html(classes='table table-bordered')
            except Exception as e:
                error = f"Invalid dictionary format: {e}"
                
    return render_template('index.html', table=table_html, error=error)

if __name__ == '__main__':
    app.run(debug=True)
