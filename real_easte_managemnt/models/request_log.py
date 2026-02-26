from odoo import fields, models


class RequestLog(models.Model):
    _name = 'request.log'
    _rec_name = 'name'
    _description = 'New Description'

    name = fields.Char()
    request = fields.Char(string="", required=False, )
    return_log = fields.Char(string="", required=False, )
    time = fields.Datetime(string="", required=False, )
    status_code = fields.Integer(string="", required=False, )
