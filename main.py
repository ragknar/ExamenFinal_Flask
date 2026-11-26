from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    promedio = None
    estado = None
    if request.method == 'POST':
        try:
            nota1 = float(request.form['nota1'])
            nota2 = float(request.form['nota2'])
            nota3 = float(request.form['nota3'])
            asistencia = float(request.form['asistencia'])
            
            promedio = (nota1 + nota2 + nota3) / 3
            # Se aprueba si el promedio es mayor o igual a 40 Y la asistencia es mayor o igual a 75%
            if promedio >= 40 and asistencia >= 75:
                estado = "APROBADO"
            else:
                estado = "REPROBADO"
        except ValueError:
            estado = "Error en los datos"
    return render_template('ejercicio1.html', promedio=promedio, estado=estado)

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mayor_nombre = None
    cantidad = None
    if request.method == 'POST':
        nombres = [
            request.form['nombre1'],
            request.form['nombre2'],
            request.form['nombre3']
        ]
        # Encontrar el nombre con más caracteres
        mayor_nombre = max(nombres, key=len)
        cantidad = len(mayor_nombre)
    return render_template('ejercicio2.html', mayor_nombre=mayor_nombre, cantidad=cantidad)

if __name__ == '__main__':
    app.run(debug=True)
