from odoo import models, fields, api


class RealEstate(models.Model):
    _name = 'real.estate'
    _description = 'Real Estate'
    _rec_name = 'name'

    partner_id = fields.Many2one(comodel_name='res.partner', string='Owner', )
    phone = fields.Char(string='Phone', related='partner_id.phone')
    name = fields.Char(string='Name', copy=False, required=False, help="Name of RealEstate")
    sequence = fields.Integer(string='Sequence')
    amount = fields.Float(string='Amount')
    unit_ids = fields.One2many(comodel_name='unit.unit', inverse_name='real_estate_id', string='units')
    tag_ids = fields.Many2many(comodel_name='real.estate.tags', relation="real_tag_ref", column1="real_estate_id",
                               column2="tag_id", string='Tags')
    new_tag_ids = fields.Many2many(comodel_name='real.estate.tags', relation="new_real_tag_ref",
                                   column1="real_estate_id", column2="tag_id", string='Tags')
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
    ], string='Status', default='draft')

    @api.model
    def create(self, vals):
        if vals['name']:
            name = vals['name']
        if vals.get('state') == 'confirm':
            self.copute_ss()
        res = super().create(vals)
        res.copute_ss()
        return res

    def copute_ss(self):
        self.partner_id.name

    @api.model_create_multi
    def create(self, vals):
        for val in vals:
            pass

    def write(self, vals):
        res = super().write(vals)
        if self.state == 'confirm' and vals.get('state'):
            pass

        if vals.get('state') == 'confirm':
            self.copute_ss()
        return res

    def unlink(self):
        if self.state == 'confirm':
            ValueError(f"Order term")
        return super().unlink()
