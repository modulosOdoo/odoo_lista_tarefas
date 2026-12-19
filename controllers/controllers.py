# -*- coding: utf-8 -*-
# from odoo import http


# class ListaTarefas(http.Controller):
#     @http.route('/lista_tarefas/lista_tarefas', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/lista_tarefas/lista_tarefas/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('lista_tarefas.listing', {
#             'root': '/lista_tarefas/lista_tarefas',
#             'objects': http.request.env['lista_tarefas.lista_tarefas'].search([]),
#         })

#     @http.route('/lista_tarefas/lista_tarefas/objects/<model("lista_tarefas.lista_tarefas"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('lista_tarefas.object', {
#             'object': obj
#         })

