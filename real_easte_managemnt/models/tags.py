from odoo import models, fields, api


class Tags(models.Model):
    _name = 'real.estate.tags'
    _description = 'Real Estate tags'
    _rec_name = 'name'

    name = fields.Char(string='Name', required=True)
    sequence = fields.Integer(string='Sequence')
