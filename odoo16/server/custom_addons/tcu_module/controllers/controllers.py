# -*- coding: utf-8 -*-
# from odoo import http


# class TcuModule(http.Controller):
#     @http.route('/tcu_module/tcu_module', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/tcu_module/tcu_module/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('tcu_module.listing', {
#             'root': '/tcu_module/tcu_module',
#             'objects': http.request.env['tcu_module.tcu_module'].search([]),
#         })

#     @http.route('/tcu_module/tcu_module/objects/<model("tcu_module.tcu_module"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('tcu_module.object', {
#             'object': obj
#         })
