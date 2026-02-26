import json
import logging
import functools
import werkzeug.wrappers

from odoo import http
from odoo.addons.real_easte_managemnt.models.common import invalid_response, valid_response
from odoo.exceptions import AccessDenied, AccessError
from odoo.http import request
from datetime import datetime

_logger = logging.getLogger(__name__)


def validate_token(func):
    @functools.wraps(func)
    def wrap(self, *args, **kwargs):
        access_token1 = False
        if request.httprequest.headers.get("token", False):
            access_token1 = request.httprequest.headers.get("token")
        # elif request.httprequest.headers.get("access-token", False):
        #     access_token1 = request.httprequest.headers.get("access-token")
        # elif request.httprequest.headers.get("Access-Token", False):
        #     access_token1 = request.httprequest.headers.get("Access-Token")
        else:
            response = {"status_code": 401, "code": "401", "message": "missing access token in request header..",
                        "er1": str(request.httprequest), "er2": str(request.httprequest.headers)}
            return response

        access_token2 = request.env["api.access_token"].sudo().search([("token", "=", access_token1)], limit=1)
        if access_token2:
            if not access_token2.is_valid():
                response = {"status_code": 403, "code": "403", "message": "token seems to have expired or invalid..", }
                return response
        else:
            response = {"status_code": 403, "code": "403", "message": "token seems to have expired or invalid..", }
            return response
        # print("access_token2.user_id" ,request, request.uid,  access_token2.user_id)
        # request.uid = access_token2.user_id.id
        return func(self, *args, **kwargs)

    return wrap


class AccessToken(http.Controller):

    @http.route("/api/v1/login", methods=["POST"], type="json", auth="none", csrf=False)
    def api_login(self, **kw):
        log_obj = request.env['request.log'].sudo()
        db = kw.get('db') or request.env.cr.dbname
        username = kw.get('username')
        password = kw.get('password')
        _credentials_includes_in_headers = all([db, username, password])
        if not _credentials_includes_in_headers:
            response = {
                "status_code": 403,
                "message": "Either of the following are missing [db, username,password].."
            }
            log_obj.create({
                "name": "/api/v1/login",
                "request": str(kw),
                "status_code": 200,
                "return_log": "Create order Successfully",
                "time": datetime.now()})
            return response
        # try:
        #     print("sssssssssssssssssssssssssssss" , username, password)
        #     request.session.authenticate(db, username, password)
        # except AccessError as aee:
        #     return invalid_response("Access error", "Error: %s" % aee.name)
        # except AccessDenied as ade:
        #     return invalid_response("Access denied", "Login, password or db invalid")
        # except Exception as e:
        #     info = "The database name is not valid {}".format((e))
        #     error = "invalid_database"
        #     _logger.error(info)
        #     return invalid_response("wrong database name", error, 403)
        credential = {'login': username, 'password': password, 'type': 'password'}
        print("sssssssssssssssssssssssssssss ررر", request.session)

        # request.session.authenticate(db, credential)

        user = request.env['res.users'].sudo().authenticate(
            credential, {'interactive': True})

        if not user:
            return {'status': 'error', 'message': 'Invalid credentials'}

        uid = request.session.uid or user.get('uid')
        print("sssssssssssssssssssssssssssss", uid, user)

        # odoo login failed:
        if not uid:
            info = "authentication failed"
            error = "authentication failed"
            _logger.error(info)
            return invalid_response(401, error, info)

        access_token = request.env["api.access_token"].find_or_create_token(user_id=uid, create=True)
        # base_url = request.env['ir.config_parameter'].sudo().get_param('web.base.url')
        response = {"status_code": 200,
                    "message": "Logged in successfully.",
                    'body': {
                        "uid": uid,
                        "token": access_token.token,
                        "token_expiry_date": access_token.token_expiry_date
                    }
                    }

        log_obj.create({
            "name": "/api/v1/login",
            "request": str(kw),
            "status_code": 200,
            "return_log": "Login Successfully",
            "time": datetime.now()
        })
        return response
