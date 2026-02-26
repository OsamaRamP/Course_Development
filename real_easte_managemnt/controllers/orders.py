import logging
from datetime import datetime

from odoo import http
from odoo.addons.real_easte_managemnt.controllers.login import validate_token
from odoo.http import request

_logger = logging.getLogger(__name__)


class CrmTempleate(http.Controller):

    @validate_token
    @http.route('/api/v1/units', type='json', auth='none', methods=['GET'], csrf=False)
    def get_units(self):
        units = request.env['unit.unit'].sudo().search([])
        return [{
            "id": u.id,
            "name": u.name,
            "partner_id": u.partner_id.id,
            "sequence": u.sequence
        } for u in units]

    @validate_token
    @http.route('/api/v1/create_units', type='json', auth='none', methods=['POST'], csrf=False)
    def create_unit(self, **data):
        unit = request.env['unit.unit'].sudo().create({
            "name": data.get("name"),
            "partner_id": data.get("partner_id"),
            "sequence": data.get("sequence")
        })

        return {
            "message": "Created successfully",
            "id": unit.id
        }

    @validate_token
    @http.route('/api/v1/update_units/<int:unit_id>', type='json', auth='none', methods=['PUT'], csrf=False)
    def update_unit(self, unit_id, **data):
        unit = request.env['unit.unit'].sudo().browse(unit_id)
        if not unit.exists():
            return {"error": "Unit not found"}

        unit.write(data)

        return {"message": "Updated successfully"}

    @validate_token
    @http.route('/api/v1/delete_units/<int:unit_id>', type='json', auth='none', methods=['DELETE'], csrf=False)
    def delete_unit(self, unit_id):
        unit = request.env['unit.unit'].sudo().browse(unit_id)
        if not unit.exists():
            return {"error": "Unit not found"}

        unit.unlink()
        return {"message": "Deleted successfully"}

    @validate_token
    @http.route('/api/v1/units', type='json', auth='none', methods=['POST'], csrf=False)
    def create_units(self, **kw):
        units = request.env['unit.unit'].sudo()
        new_id = kw.get('id')
        name = kw.get('name')
        price = kw.get('id')
        vals = {
            "new_id": new_id,
            "name": name,
            "price": price
        }
        units.create(vals)

    @validate_token
    @http.route('/api/v1/units', auth='none', csrf=False, methods=["GET"])
    def get_units(self, **kw):
        uid = kw.get('uid')
        units = request.env['unit.unit'].context(user_id=uid).search([('state', '=', 'new')])
        vals = []
        for unit in units:
            val = {
                'name': unit.name,
                "id": unit.id,
                'note': unit.note,
                'area': unit.area,
                'seq': unit.sequence
            }
            vals.append(val)
            request.env['unit.unit'].sudo().create(val)
        response = {
            "status_code": 200,
            "message": "success get units",
            "body": vals
        }
        return response
