# -*- coding: utf-8 -*-
{
    'name': 'Modulo TCU',

    'summary': 'Gestión de TCU',

    'description': '''
        Módulo para gestión de solicitudes TCU
    ''',

    'author': 'Prueba UIA',
    'website': 'https://uia.ac.cr/',

    'category': 'Custom',
    'version': '1.0',

    'depends': ['base'],

    'data': [
        'security/ir.model.access.csv',
        'views/actions.xml',
        'views/menus.xml',
        'views/estudiante_view.xml',
        'views/solicitud_view.xml',
    ],

    'demo': [],

    'installable': True,
    'application': True,
    'auto_install': False,
}