from flask import Flask, request, jsonify, send_from_directory
import os

app = Flask(__name__)

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/backend', methods=['POST'])
def handle_request():
    data = request.json
    dato1 = data.get('dato1')
    dato2 = data.get('dato2')
    
    # Aquí procesamos los datos y generamos un archivo
    filename = f"archivo_generado_{dato1}_{dato2}.py"
    with open(filename, 'w') as f:
        f.write(f"# Archivo generado con datos:\n# Dato1: {dato1}\n# Dato2: {dato2}")
    
    # Devolvemos la URL del archivo generado
    response_data = {
        'url': f'/{filename}'
    }
    return jsonify(response_data)

@app.route('/<path:filename>')
def serve_file(filename):
    return send_from_directory('.', filename)

if __name__ == '__main__':
    app.run(port=8000, debug=True)