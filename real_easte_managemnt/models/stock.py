import requests
from odoo import fields, models


class StockPackage(models.Model):
    _inherit = 'stock.package'

    def bosta_create_order(self):
        url = 'http://app.bosta.co/bosta_create_order'
        data = {}
        try:
            res = requests.post(url, data=data)
        except Exception as e:
            print(e)

    def button_validate(self):
        super().button_validate()
        self.company_id.bosta_login()
        self.bosta_create_order()

    def create(self):
        self.bosta_create_order()
