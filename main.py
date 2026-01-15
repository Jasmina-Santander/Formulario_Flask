from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    promedio = ""
    estado = ""

    if request.method == 'POST':
        n1 = float(request.form['nota1'])
        n2 = float(request.form['nota2'])
        n3 = float(request.form['nota3'])
        asistencia = int(request.form['asistencia'])

        promedio = (n1 + n2 + n3) / 3
        if promedio >= 40 and asistencia >= 75:
             estado = "Aprobado"
        else:
             estado = "Reprobado"

    return render_template(
        'ejercicio1.html',
        promedio=promedio, 
        estado=estado
    )


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    nombre_largo = ""
    cantidad = ""

    if request.method == 'POST':
        nombre1 = request.form.get('nombre1')
        nombre2 = request.form.get('nombre2')
        nombre3 = request.form.get('nombre3')

        nombres = [nombre1, nombre2, nombre3]
        nombre_largo = max(nombres, key=len)

        return render_template(
            'ejercicio2.html',
            nombre=nombre_largo,
            cantidad=len(nombre_largo)
        )
    
    return render_template('ejercicio2.html')    

if __name__ == '__main__':
    app.run(debug=True)