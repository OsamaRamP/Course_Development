from odoo import models, fields, api
from datetime import date, datetime

import requests
from odoo import models, fields, _
from odoo.exceptions import UserError


def convert_dates(obj):
    """Recursively convert date/datetime objects to ISO strings"""
    if isinstance(obj, (date, datetime)):
        return obj.isoformat()
    elif isinstance(obj, dict):
        return {k: convert_dates(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [convert_dates(item) for item in obj]
    return obj


class units(models.Model):
    _name = 'unit.unit'

    partner_id = fields.Many2one('res.partner', string='Owner')
    name = fields.Char(string='Name')
    sequence = fields.Integer(string='Sequence')
    note = fields.Char(string='Note')
    real_estate_id = fields.Many2one('real.estate', string='Real Estate')
    state = fields.Selection([('new', "New"), ('rent', 'Rent')], string='State')
    area = fields.Integer(string='Area')

    def create(self, vale):
        res = super().create(vale)
        if res.check_token():
            res.create_unit()
        return res

    def confrim(self):
        self.check_token()
        if self.app:
            self.update_app()

    def write(self, vals):
        self.login_app()
        if vals.get('name'):
            self.update_app(vals)
        return super().write()

    def login_app(self):
        for rec in self:
            woo_app_url = rec.compay_id.app_url + "/api/v1/login"
            app_user_name = rec.compay_id.app_user
            app_password = rec.compay_id.app_pass
            if not app_user_name or not app_password:
                raise UserError(_('Missing Config Data ! Please Check Your Config Data !'))

            headers = {
                'content-type': 'application/json',
            }
            data = {
                "username": app_user_name,
                "password": app_password
            }
            data['username'] = app_user_name
            data['password'] = app_password

            data_send = {
                'params': data
            }
            print(data_send)

            try:
                response = requests.post(woo_app_url, json=data_send, headers=headers)
                res = response.json()
            except Exception as e:
                raise UserError(_('Something Went Wrong 09! ' + str(e)))

            if response and response.status_code == 200 and res['body']['status_code'] == 200:
                rec.branch_id.write({
                    "app_token": res['result']['body']['token'],
                    "app_user_id": res['result']['body']['uid'],
                })
                return True
            else:
                raise UserError(_('Something Went Wrong 2!'))
        else:
            raise UserError(_('Something Went Wrong 3 !'))

    def check_and_create_invoice_from_integration(self, amount, discount=0):
        for rec in self:
            if not rec.branch_id.app_url:
                return
            app_token = rec.branch_id.app_token
            if app_token:
                if rec.check_token(app_token):
                    token_is_valid = True
                else:
                    if rec.login_app():
                        token_is_valid = True

            else:
                if rec.login_app():
                    token_is_valid = True

            if token_is_valid:
                rec.create_invoice_integration(amount, discount)
            else:
                raise UserError(_('Invalid Token ! Please Check Your Token !'))

    def check_token(self):
        if self.compay_id.token:
            if self.compay_id.tocken_exper > datetime.now():
                token_is_valid = True
            else:
                self.login_app()
                token_is_valid = True
        else:
            self.login_app()
            token_is_valid = True
        return token_is_valid

    def create_unit(self):
        for rec in self:
            woo_app_url = rec.branch_id.app_url + "/api/v1/create_units"
            headers = {
                'token': rec.branch_id.app_token,
                'Content-Type': 'application/json',
                "Accept": "application/json",
            }

            data = {
                "name": rec.name,
                "sequence": rec.sequence,
                "real_estate_id": rec.real_estate_id.id,
                "partner": {
                    "id": rec.partner_id.id,
                    "name": rec.partner_id.name,
                    "vat": rec.partner_id.vat,
                    "phone": rec.partner_id.phone,
                },
            }
            print("data", data)
            # data = convert_dates(data)
            # Debug: Log the payload before sending

            try:
                response = requests.post(
                    woo_app_url,
                    json={'params': data},  # Use json parameter
                    headers=headers,
                    timeout=120  # Add timeout
                )
                res = response.json()
                if res.get("result").get("status_code") == 200:
                    return True
                else:
                    raise UserError(_('Something Went Wrong ! 3'))

            except Exception as e:
                raise UserError(_('Something Went Wrong ! 2 >>' + str(e)))
