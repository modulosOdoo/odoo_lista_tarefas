# -*- coding: utf-8 -*-
# from odoo import http


# class ListaTarefas(http.Controller):
#     @http.route('/odoo_lista_tarefas/odoo_lista_tarefas', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/odoo_lista_tarefas/odoo_lista_tarefas/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('odoo_lista_tarefas.listing', {
#             'root': '/odoo_lista_tarefas/odoo_lista_tarefas',
#             'objects': http.request.env['odoo_lista_tarefas.odoo_lista_tarefas'].search([]),
#         })

#     @http.route('/odoo_lista_tarefas/odoo_lista_tarefas/objects/<model("odoo_lista_tarefas.odoo_lista_tarefas"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('odoo_lista_tarefas.object', {
#             'object': obj
#         })

