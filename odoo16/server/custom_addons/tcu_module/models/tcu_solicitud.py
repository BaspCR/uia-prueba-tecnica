from odoo import models, fields, api
from odoo.exceptions import ValidationError


class TcuSolicitud(models.Model):
    _name = 'tcu.solicitud'
    _description = 'Solicitudes de TCU'
    _rec_name = 'nombre_estudiante'

    nombre_estudiante = fields.Char(string="Nombre")

    telefono_estudiante = fields.Char(
        string="Teléfono"
    )

    carnet_estudiante = fields.Char(
        string="Carnet"
    )

    correo_estudiante = fields.Char(
        string="Correo"
    )

    identificacion_estudiante = fields.Char(
        string="Identificación"
    )
    
    periodo_id = fields.Many2one(
        'tcu.periodo',
        string="Periodo"
    )

    tcu_place = fields.Char(
        string="Lugar TCU"
    )

    responsible = fields.Char(
        string="Encargado del estudiante"
    )

    request_date = fields.Date(
        string="Fecha Solicitud",
        default=fields.Date.today
    )

    state = fields.Selection([
        ('revision', 'En revisión'),
        ('pendiente', 'Pendiente'),
        ('rechazado', 'Rechazado'),
        ('aprobado', 'Aprobado')
    ],
    default='revision',
    string="Estado")

    observations = fields.Text(
        string="Observaciones"
    )

    document_1 = fields.Binary(
        string="Documento Identificación"
    )

    document_1_name = fields.Char(
        string="Nombre Documento 1"
    )

    document_2 = fields.Binary(
        string="Carta de aceptación"
    )

    document_2_name = fields.Char(
        string="Nombre Documento 2"
    )

    manual_mode = fields.Boolean(
        string="Modo manual"
    )

    show_observations = fields.Boolean(
        string="Mostrar observaciones",
        default=False
    )
    
    def action_review(self):

        for rec in self:
            rec.state = 'revision'
            rec.show_observations = False

    def action_pending(self):

        for rec in self:

            # primera vez mostrar campo observacion
            if not rec.show_observations:

                rec.observations = False
                rec.show_observations = True

                return {
                    'warning': {
                        'title': 'Observaciones requeridas',
                        'message': 'Debe agregar observaciones antes de pasar a Pendiente.'
                    }
                }

            # segunda vez validar texto
            if not rec.observations:

                return {
                    'warning': {
                        'title': 'Observaciones requeridas',
                        'message': 'Debe escribir una observación.'
                    }
                }

            rec.state = 'pendiente'
            rec.show_observations = False


    def action_reject(self):

        for rec in self:

            # primera vez mostrar campo observacion
            if not rec.show_observations:

                rec.observations = False
                rec.show_observations = True

                return {
                    'warning': {
                        'title': 'Observaciones requeridas',
                        'message': 'Debe agregar observaciones antes de Rechazar.'
                    }
                }

            # segunda vez validar texto
            if not rec.observations:

                return {
                    'warning': {
                        'title': 'Observaciones requeridas',
                        'message': 'Debe escribir una observación.'
                    }
                }

            rec.state = 'rechazado'
            rec.show_observations = False

    def action_approve(self):

        for rec in self:
            rec.state = 'aprobado'
            rec.show_observations = False


    def action_send_email(self):

        self._send_email_notification()

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Correo enviado',
                'message': 'El correo fue enviado correctamente.',
                'type': 'success',
                'sticky': False,
            }
        }

    def _send_email_notification(self):

        template = self.env.ref(
            'tcu_module.mail_template_tcu_state_change',
            raise_if_not_found=False
        )

        if not template:
            return

        for rec in self:

            if rec.correo_estudiante:

                template.send_mail(
                    rec.id,
                    force_send=True
                )

    @api.onchange('manual_mode')
    def _onchange_manual_mode(self):

        if self.manual_mode:

            return {
                'warning': {
                    'title': 'Modo manual activado',
                    'message': 'Ahora puede editar los datos del estudiante'
                }
            }

    def write(self, vals):
        return super(TcuSolicitud, self).write(vals)