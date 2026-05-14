from odoo import models, fields, api
from odoo.exceptions import ValidationError

class TcuEstudiante(models.Model):
    _name = 'tcu.estudiante'
    _description = 'Estudiante'

    name = fields.Char()
    identification = fields.Char()
    carnet = fields.Char()
    email = fields.Char()
    phone = fields.Char()


