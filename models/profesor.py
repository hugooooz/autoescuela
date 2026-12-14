from odoo import models, fields, api


class Profesor(models.Model):
    _name = 'autoescuela.profesor'
    _description = 'Permite definir las caracteristicas de un profesor'

    name = fields.Char(string='Nombre y apellidos', required=True)
    dni = fields.Char(string='DNI', required=True)
    coche = fields.Char(string='Coche')
    matricula = fields.Char(string='Matricula')

    autoescuela_id = fields.Many2one(
        'autoescuela.autoescuela',
        string='Autoescuela'
    )

    incorporacion = fields.Date(string='Fecha de incorporacion')

    antiguedad = fields.Integer(
        string='Antiguedad',
        compute='_calcular_antiguedad'
    )

    alumno_ids = fields.One2many(
        'autoescuela.alumno',
        'profesor_id',
        string='Alumnos'
    )

    _sql_constraints = [
        (
            'dni_unico',
            'UNIQUE(dni)',
            'Ya existe un profesor con ese DNI.'
        )
    ]

    @api.depends('incorporacion')
    def _calcular_antiguedad(self):
        hoy = fields.Date.today()

        for profesor in self:
            if profesor.incorporacion:
                fecha = profesor.incorporacion
                anios = hoy.year - fecha.year

                if (hoy.month, hoy.day) < (fecha.month, fecha.day):
                    anios = anios - 1

                profesor.antiguedad = max(0, anios)
            else:
                profesor.antiguedad = 0
