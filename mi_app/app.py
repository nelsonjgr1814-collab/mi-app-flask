from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def conectar_bd():
    return sqlite3.connect("datos.db")

# Crear tabla si no existe
with conectar_bd() as conn:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            edad INTEGER NOT NULL
        )
    """)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/procesar", methods=["POST"])
def procesar():
    nombre = request.form["nombre"]
    edad = request.form["edad"]

    with conectar_bd() as conn:
        conn.execute("INSERT INTO usuarios (nombre, edad) VALUES (?, ?)", (nombre, edad))
        conn.commit()

    mensaje = f"Se ha registrado correctamente: {nombre}, {edad} años."
    return render_template("resultado.html", mensaje=mensaje)

@app.route("/lista")
def lista():
    with conectar_bd() as conn:
        registros = conn.execute("SELECT id, nombre, edad FROM usuarios").fetchall()
    return render_template("lista.html", registros=registros)

@app.route("/eliminar/<int:id>")
def eliminar(id):
    with conectar_bd() as conn:
        conn.execute("DELETE FROM usuarios WHERE id = ?", (id,))
        conn.commit()
    return redirect("/lista")

@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    if request.method == "POST":
        nombre = request.form["nombre"]
        edad = request.form["edad"]
        with conectar_bd() as conn:
            conn.execute("UPDATE usuarios SET nombre = ?, edad = ? WHERE id = ?", (nombre, edad, id))
            conn.commit()
        return redirect("/lista")
    else:
        with conectar_bd() as conn:
            usuario = conn.execute("SELECT nombre, edad FROM usuarios WHERE id = ?", (id,)).fetchone()
        return render_template("editar.html", id=id, usuario=usuario)

if __name__ == "__main__":
    app.run(debug=True)
