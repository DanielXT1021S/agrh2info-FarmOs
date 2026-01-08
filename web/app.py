from flask import Flask, render_template, request, send_file
import os

app = Flask(__name__)

@app.route('/web/templates')
def index():
    return render_template('index.html')

@app.route('/web/templates/modify', methods=['POST'])
def modify():
    value1 = request.form['value1']
    value2 = request.form['value2']

    with open('template.py', 'r') as file:
        data = file.read()
    
    data = data.replace('PLACEHOLDER1', value1)
    data = data.replace('PLACEHOLDER2', value2)

    modified_file_path = os.path.join('static', 'download', 'modified_script.py')
    with open(modified_file_path, 'w') as file:
        file.write(data)

    return send_file(modified_file_path, as_attachment=True)

if __name__ == '__main__':
    app.run()
