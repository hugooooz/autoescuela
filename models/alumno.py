from odoo import models, fields


class Alumno(models.Model):
    _name = 'autoescuela.alumno'
    _description = 'Permite definir las caracteristicas de un alumno'

    name = fields.Char(string='Nombre y apellidos', required=True)
    dni = fields.Char(string='DNI', required=True)

    autoescuela_id = fields.Many2one(
        'autoescuela.autoescuela',
        string='Autoescuela'
    )

    profesor_id = fields.Many2one(
        'autoescuela.profesor',
        string='Profesor'
    )

    examen_ids = fields.One2many(
        'autoescuela.examen',
        'alumno_id',
        string='Examenes'
    )

    domicilio = fields.Char(string='Domicilio')
    matricula = fields.Char(string='Numero de matricula')

    _sql_constraints = [
        (
            'matricula_unica',
            'UNIQUE(matricula)',
            'Ya existe un alumno con ese numero de matricula.'
        )
    ]
