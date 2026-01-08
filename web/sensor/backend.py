#!/usr/bin/env python3
import cgi
import cgitb
import json
import os
import sys

# Habilitar trazas de error detalladas
cgitb.enable()

# Configurar la codificación de salida
sys.stdout.reconfigure(encoding='utf-8')

def handle_web_request():
    print("Content-Type: application/json")
    print()
    
    if os.environ.get('REQUEST_METHOD') == 'POST':
        # Leer los datos POST
        content_length = int(os.environ.get('CONTENT_LENGTH', 0))
        post_data = sys.stdin.read(content_length)
        try:
            data = json.loads(post_data)
            dato1 = data.get('dato1')
            dato2 = data.get('dato2')

            # Generar un nombre de archivo único
            filename = f"archivo_generado_{dato1}_{dato2}.py"
            filepath = os.path.join(os.path.dirname(__file__), filename)

            # Escribir el archivo
            with open(filepath, 'w') as f:
                f.write(f"# Archivo generado con datos:\n# Dato1: {dato1}\n# Dato2: {dato2}")

            # Preparar la respuesta JSON
            response_data = {
                'url': f'/agrh2info/web/sensor/{filename}'
            }

            # Enviar la respuesta JSON
            print(json.dumps(response_data))
        except Exception as e:
            print(json.dumps({'error': str(e), 'post_data': post_data}))
    else:
        # Para solicitudes GET o ejecución directa, mostrar un mensaje de prueba
        print(json.dumps({'message': 'El script está funcionando correctamente'}))

def main():
    if 'REQUEST_METHOD' in os.environ:
        handle_web_request()
    else:
        # Ejecución desde línea de comandos
        print("Ejecutando en modo de prueba (línea de comandos)")
        print("Content-Type: application/json")
        print()
        print(json.dumps({'message': 'El script está funcionando correctamente en modo de prueba'}))

if __name__ == "__main__":
    main()