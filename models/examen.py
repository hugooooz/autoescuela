from odoo import models, fields, api


class Examen(models.Model):
    _name = 'autoescuela.examen'
    _description = 'Permite definir las caracteristicas de un examen'

    name = fields.Char(
        string='Codigo',
        readonly=True,
        default='Nuevo',
        copy=False
    )

    fecha = fields.Date(string='Fecha del examen')

    autoescuela_ids = fields.Many2many(
        'autoescuela.autoescuela',
        'autoescuela_autoescuela_examen_rel',
        'examen_id',
        'autoescuela_id',
        string='Autoescuelas'
    )

    alumno_id = fields.Many2one(
        'autoescuela.alumno',
        string='Alumno',
        required=True
    )

    moneda_id = fields.Many2one(
        'res.currency',
        string='Moneda',
        default=lambda self: self.env.ref('base.EUR'),
        required=True
    )

    precio = fields.Monetary(
        string='Precio del examen',
        currency_field='moneda_id'
    )

    clases = fields.Integer(string='Numero de clases')

    carnet = fields.Char(
        string='Tipo de carnet',
        required=True,
        help='AM: Ciclomotores hasta 50 cc. '
             'A1: Motocicletas hasta 11 kW. '
             'A2: Motocicletas hasta 35 kW. '
             'A: Motocicletas sin limite. '
             'B: Automoviles hasta 3500 kg.'
    )

    aprobado = fields.Boolean(
        string='Aprobado',
        default=False
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'Nuevo') == 'Nuevo':
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'autoescuela.examen'
                ) or 'Nuevo'

        return super().create(vals_list)

    @api.depends('name', 'carnet')
    def _compute_display_name(self):
        for examen in self:
            examen.display_name = (
                f"Codigo Examen: {examen.name} - Carnet: {examen.carnet}"
            )
