# from odoo import http


# class RealEasteManagemnt(http.Controller):
#     @http.route('/real_easte_managemnt/real_easte_managemnt', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/real_easte_managemnt/real_easte_managemnt/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('real_easte_managemnt.listing', {
#             'root': '/real_easte_managemnt/real_easte_managemnt',
#             'objects': http.request.env['real_easte_managemnt.real_easte_managemnt'].search([]),
#         })

#     @http.route('/real_easte_managemnt/real_easte_managemnt/objects/<model("real_easte_managemnt.real_easte_managemnt"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('real_easte_managemnt.object', {
#             'object': obj
#         })

