from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Curso(db.Model):

    __tablename__ = "cursos"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(80), nullable=False)
    duracion_hs = db.Column(db.Integer, nullable=False)

    def to_dict(self):

        return {
            "id": self.id,
            "nombre": self.nombre,
            "duracion_hs": self.duracion_hs
        }