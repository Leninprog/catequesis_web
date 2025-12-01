from flask import Flask, render_template, request, redirect, url_for
from db import get_connection

app = Flask(__name__)

# ---------------------------
# READ: listar estudiantes activos
# ---------------------------
@app.route("/")
@app.route("/estudiantes")
def listar_estudiantes():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT idEstudiante, cedula, nombre, apellido, fechaNacimiento,
               direccion, telefonoRepresentante, nombreRepresentante,
               Parroquia_idParroquia, activo
        FROM catequesis.Estudiante
        WHERE activo = 1
        ORDER BY idEstudiante DESC
    """)
    estudiantes = cur.fetchall()
    conn.close()
    return render_template("estudiantes_list.html",
                           estudiantes=estudiantes,
                           desactivados=False)

# ---------------------------
# READ: listar estudiantes desactivados
# ---------------------------
@app.route("/estudiantes/desactivados")
def listar_desactivados():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT idEstudiante, cedula, nombre, apellido, fechaNacimiento,
               direccion, telefonoRepresentante, nombreRepresentante,
               Parroquia_idParroquia, activo
        FROM catequesis.Estudiante
        WHERE activo = 0
        ORDER BY idEstudiante DESC
    """)
    estudiantes = cur.fetchall()
    conn.close()
    return render_template("estudiantes_list.html",
                           estudiantes=estudiantes,
                           desactivados=True)

# ---------------------------
# CREATE: formulario + guardar
# ---------------------------
@app.route("/estudiantes/nuevo", methods=["GET", "POST"])
def nuevo_estudiante():
    if request.method == "POST":
        data = (
            request.form["cedula"],
            request.form["nombre"],
            request.form["apellido"],
            request.form["fechaNacimiento"],
            request.form["direccion"],
            request.form["telefonoRepresentante"],
            request.form["nombreRepresentante"],
            request.form["parroquia"]
        )

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO catequesis.Estudiante
            (cedula, nombre, apellido, fechaNacimiento, direccion,
             telefonoRepresentante, nombreRepresentante, Parroquia_idParroquia, activo)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, 1)
        """, data)
        conn.commit()
        conn.close()

        return redirect(url_for("listar_estudiantes"))

    return render_template("estudiantes_form.html", estudiante=None)

# ---------------------------
# UPDATE: formulario + editar
# ---------------------------
@app.route("/estudiantes/editar/<int:id>", methods=["GET", "POST"])
def editar_estudiante(id):
    conn = get_connection()
    cur = conn.cursor()

    if request.method == "POST":
        data = (
            request.form["cedula"],
            request.form["nombre"],
            request.form["apellido"],
            request.form["fechaNacimiento"],
            request.form["direccion"],
            request.form["telefonoRepresentante"],
            request.form["nombreRepresentante"],
            request.form["parroquia"],
            id
        )
        cur.execute("""
            UPDATE catequesis.Estudiante
            SET cedula=?, nombre=?, apellido=?, fechaNacimiento=?, direccion=?,
                telefonoRepresentante=?, nombreRepresentante=?, Parroquia_idParroquia=?
            WHERE idEstudiante=?
        """, data)
        conn.commit()
        conn.close()
        return redirect(url_for("listar_estudiantes"))

    cur.execute("""
        SELECT idEstudiante, cedula, nombre, apellido, fechaNacimiento,
               direccion, telefonoRepresentante, nombreRepresentante, Parroquia_idParroquia
        FROM catequesis.Estudiante
        WHERE idEstudiante=?
    """, id)
    estudiante = cur.fetchone()
    conn.close()

    return render_template("estudiantes_form.html", estudiante=estudiante)

# ---------------------------
# DELETE LÓGICO: desactivar estudiante
# ---------------------------
@app.route("/estudiantes/eliminar/<int:id>", methods=["POST"])
def eliminar_estudiante(id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE catequesis.Estudiante
        SET activo = 0
        WHERE idEstudiante = ?
    """, id)
    conn.commit()
    conn.close()
    return redirect(url_for("listar_estudiantes"))

# ---------------------------
# REACTIVAR estudiante
# ---------------------------
@app.route("/estudiantes/reactivar/<int:id>", methods=["POST"])
def reactivar_estudiante(id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE catequesis.Estudiante
        SET activo = 1
        WHERE idEstudiante = ?
    """, id)
    conn.commit()
    conn.close()
    return redirect(url_for("listar_desactivados"))

if __name__ == "__main__":
    app.run(debug=True)
