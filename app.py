from flask import Flask, jsonify, request
from models import db, Curso

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///inove.db"

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route("/cursos", methods=["GET"])
def listar_cursos():

    cursos = Curso.query.all()

    return jsonify(
        [curso.to_dict() for curso in cursos]
    ), 200


@app.route("/cursos", methods=["POST"])
def crear_curso():

    datos = request.get_json()

    nuevo = Curso(
        nombre=datos["nombre"],
        duracion_hs=datos["duracion_hs"]
    )

    db.session.add(nuevo)
    db.session.commit()

    return jsonify(
        nuevo.to_dict()
    ), 201


@app.route("/cursos/<int:id>", methods=["DELETE"])
def eliminar_curso(id):

    curso = db.session.get(Curso, id)

    if not curso:

        return jsonify({
            "error": "Curso no encontrado"
        }), 404

    db.session.delete(curso)
    db.session.commit()

    return "", 204


if __name__ == "__main__":

    app.run(debug=True)