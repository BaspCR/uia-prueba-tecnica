from odoo import models, fields, api


class TcuPeriodo(models.Model):
    _name = 'tcu.periodo'
    _description = 'Periodo TCU'

    _active_name = False

    name = fields.Char(string="Nombre", required=True)
    active = fields.Boolean(default=True)

    year = fields.Selection(
        selection=[(str(y), str(y)) for y in range(fields.Date.today().year,
                                                     fields.Date.today().year + 5)],
        string="Año",
        required=True
    )

    date_start = fields.Date(string="Fecha Inicio")
    date_end = fields.Date(string="Fecha Final")
    
    @api.model
    def search(self, args, offset=0, limit=None, order=None, count=False):

        return super(
            TcuPeriodo,
            self.with_context(active_test=False)
        ).search(
            args,
            offset=offset,
            limit=limit,
            order=order,
            count=count
        )