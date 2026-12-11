{
    'name': 'Autoescuela',
    'summary': 'Gestion de autoescuelas',
    'description': 'Aplicacion para gestionar autoescuelas, profesores, alumnos y examenes',
    'author': 'Hugo Monjas Navas y Javier Blanco Calleja',
    'category': 'Autoescuela',
    'version': '17.0.1.0.0',
    'depends': ['base'],

    'data': [
        'security/autoescuela_security.xml',
        'security/ir.model.access.csv',

        'data/autoescuela_sequence.xml',

        'views/autoescuela_autoescuela_view.xml',
        'views/autoescuela_alumno_view.xml',
        'views/autoescuela_profesor_view.xml',
        'views/autoescuela_examen_view.xml',

        'views/autoescuela_menus.xml',
    ],

    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
