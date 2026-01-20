

from odoo import models, fields, api


class RealEstate(models.Model):
    _name = 'real.estate'
    _description = 'Real Estate'
    _rec_name = 'name'


    name = fields.Char(string='Name'    )
    sequence = fields.Integer(string='Sequence')
    amount = fields.Float(string='Amount')
    description = fields.Text()
    note = fields.Text()
    date = fields.Date()
    date_from = fields.Date()
    date_to = fields.Datetime()
    image = fields.Binary()
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirm', 'Confirm'),
        ('cancel', 'Cancel'),
    ])
