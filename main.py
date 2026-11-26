from flask import Flask, render_template, request

app = Flask(__name__)

VALOR_TARRO = 9000

USUARIOS_REGISTRADOS = {
    "juan": {"contrasena": "admin", "rol": "Administrador"},
    "pepe": {"contrasena": "user", "rol": "Usuario"}
}


def calcular_compra(nombre: str, edad: int, cantidad: int) -> dict:
    """Calcula el total sin descuento, el descuento aplicable según edad y el total a pagar."""
    total_sin_descuento = cantidad * VALOR_TARRO

    if 18 <= edad <= 30:
        porcentaje_descuento = 0.15
    elif edad > 30:
        porcentaje_descuento = 0.25
    else:
        porcentaje_descuento = 0.0

    descuento = total_sin_descuento * porcentaje_descuento
    total_a_pagar = total_sin_descuento - descuento

    return {
        "nombre": nombre,
        "total_sin_descuento": total_sin_descuento,
        "descuento": descuento,
        "total_a_pagar": total_a_pagar
    }


def verificar_credenciales(nombre: str, contrasena: str) -> str:
    """Verifica el usuario y contraseña ingresados contra los usuarios registrados."""
    usuario = USUARIOS_REGISTRADOS.get(nombre)
    if usuario and usuario["contrasena"] == contrasena:
        return f"Bienvenido {usuario['rol']} {nombre}"
    return "Usuario o contraseña incorrectos"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    error = None

    if request.method == "POST":
        try:
            nombre = request.form.get("nombre", "").strip()
            edad = int(request.form.get("edad", 0))
            cantidad = int(request.form.get("cantidad", 0))

            if not nombre or edad < 0 or cantidad <= 0:
                error = "Por favor, ingresa valores válidos."
            else:
                resultado = calcular_compra(nombre, edad, cantidad)
        except ValueError:
            error = "Error: la edad y la cantidad deben ser números enteros."

    return render_template("ejercicio1.html", resultado=resultado, error=error)


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        contrasena = request.form.get("contrasena", "")
        mensaje = verificar_credenciales(nombre, contrasena)

    return render_template("ejercicio2.html", mensaje=mensaje)


if __name__ == "__main__":
    app.run(debug=True)
