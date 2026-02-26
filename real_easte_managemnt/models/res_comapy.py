from odoo import models, fields, _
from odoo.exceptions import UserError
import requests


class ResCompany(models.Model):
    _inherit = 'res.company'

    app_url = fields.Char(string="Application URL")

    app_token = fields.Char(string="Application User")
    app_token_exper = fields.Datetime(string="Application User")

    bosta_user = fields.Char(string="Application User")
    bosta_pass = fields.Char(string="Application Password")

    def bosta_create_account(self):
        url = 'https://app.bosta.co/api/v2/users/business/admin'
        body = {
            "email": self.bosta_user,
            "password": self.bosta_pass,
            "profile": {
                "firstName": self.name,
                "lastName": self.name,
                "phone": self.phone
            },
            "heardAboutUsFrom": "Facebook",
            "monthlyShipmentVolume": "LITE",
            "countryId": "60e4482c7cb7d4bc4849c4d5"}
        try:
            response = requests.post(url, json=body, )
            res = response.json()
        except Exception as e:
            raise UserError(_('Something Went Wrong 09! ' + str(e)))

    def bosta_login(self):
        url = 'http://app.bosta.co/api/v2/users/login'
        body = {

            "email": self.bosta_user,
            "password": self.bosta_pass

        }
        try:
            response = requests.post(url, json=body, )
            res = response.json()
        except Exception as e:
            raise UserError(_('Something Went Wrong 09! ' + str(e)))
