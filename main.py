from flask import Flask, render_template, request

app = Flask(__name__)

PRECIO_TARRO = 9000

USUARIOS = {
    "juan": ("admin", "Administrador"),
    "pepe": ("user", "Usuario"),
}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    if request.method == "POST":
        nombre = request.form["nombre"]
        edad = int(request.form["edad"])
        tarros = int(request.form["tarros"])

        total_sin_descuento = PRECIO_TARRO * tarros

        if edad > 30:
            porcentaje = 0.25
        elif edad >= 18:
            porcentaje = 0.15
        else:
            porcentaje = 0

        descuento = total_sin_descuento * porcentaje
        total_a_pagar = total_sin_descuento - descuento

        resultado = {
            "nombre": nombre,
            "total_sin_descuento": total_sin_descuento,
            "descuento": descuento,
            "total_a_pagar": total_a_pagar,
        }
    return render_template("ejercicio1.html", resultado=resultado)


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None
    if request.method == "POST":
        usuario = request.form["usuario"].strip()
        clave = request.form["clave"]

        datos = USUARIOS.get(usuario)
        if datos and datos[0] == clave:
            mensaje = f"Bienvenido {datos[1]} {usuario}"
        else:
            mensaje = "Usuario o contraseña incorrectos"
    return render_template("ejercicio2.html", mensaje=mensaje)


if __name__ == "__main__":
    app.run(debug=True)
