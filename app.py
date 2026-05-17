import os
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Crear base de datos
def init_db():
    conexion = sqlite3.connect("citas.db")
    cursor = conexion.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS citas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cliente TEXT,
        servicio TEXT,
        hora TEXT,
        precio REAL
    )
    """)

    conexion.commit()
    conexion.close()

init_db()

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/guardar", methods=["POST"])
def guardar():

    cliente = request.form["cliente"]
    servicio = request.form["servicio"]
    hora = request.form["hora"]
    precio = request.form["precio"]

    conexion = sqlite3.connect("citas.db")
    cursor = conexion.cursor()

    cursor.execute("""
    INSERT INTO citas (cliente, servicio, hora, precio)
    VALUES (?, ?, ?, ?)
    """, (cliente, servicio, hora, precio))

    conexion.commit()
    conexion.close()

    return redirect("/citas")


@app.route("/citas")
def citas():

    conexion = sqlite3.connect("citas.db")
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM citas")
    datos = cursor.fetchall()

    conexion.close()

    total = sum(float(cita[4]) for cita in datos)

    return render_template("citas.html", citas=datos, total=total)


@app.route("/eliminar/<int:id>")
def eliminar(id):

    conexion = sqlite3.connect("citas.db")
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM citas WHERE id = ?", (id,))

    conexion.commit()
    conexion.close()

    return redirect("/citas")


# 🔥 IMPORTANTE PARA RENDER
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)