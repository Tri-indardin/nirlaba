from odoo import _, api, fields, models, tools
from odoo.exceptions import except_orm, UserError, Warning
import requests
import urllib
import re
import logging
from odoo import http
import json

_logger = logging.getLogger(__name__)


import logging
from odoo import http
from odoo.http import request, serialize_exception as _serialize_exception, content_disposition
from odoo import api, fields, models, tools, _
import datetime
from werkzeug import urls
import functools
import urllib
import requests
import re
_logger = logging.getLogger(__name__)


class GateWaysetup(models.Model):
    _name = "gateway_setup_giftdata"
    _description = "GateWay Setup"

    name = fields.Char(required=True, string='Name')
    gateway_url = fields.Char(required=True, string='GateWay Url' ,default='http://api.zisindosat.id/v1/reward/data/send')
    quota_url = fields.Char(required=True, string='Quota Url' ,default='http://api.zisindosat.id/v1/reward/data/quota')
    mobile = fields.Char('Mobile')
    limit = fields.Float(string="Min Nominal", default='100000')
    nominal = fields.Float(string="Nominal", default='100000')
    api_token = fields.Char('Token')
    expired = fields.Char('Expired')
    quota = fields.Char('Quota')
    active = fields.Boolean('Active',default=True)

    @api.model
    def send_giftdata_link(self,mobile_no,nominal):
        nominal = float(nominal)
        try :
            mobile_no = int(mobile_no)
        except Exception as e:
                return e

        getaway = self.env['gateway_setup_giftdata'].sudo().search([('active','=',True)],limit=1)
        gateway_url = getaway.gateway_url
        rendered_token = getaway.api_token
        limit = getaway.limit
        model = getaway.id

        
        if nominal >= limit :
            headers = {
              'Authorization': rendered_token
            }

            gift_value = {
                "phone" : mobile_no,
            }

            try:
                response = requests.post(gateway_url, headers=headers, data = gift_value).text
                resp = json.loads(response)

                model = model
                transaction_id = resp['Data']['TransactionID']
                mobile_no = resp['Data']['Phone']
                message = resp['Message']
                self.env['giftdata_track'].giftdata_track_create(model,transaction_id, mobile_no, message )
                return message

            except Exception as e:
                return e

            raise Warning(response)

    # @api.model
    def giftdata_action(self):
        response = self.send_giftdata_link(self.mobile,self.nominal)
        # raise Warning(response)

    @api.model
    def cek_quota_link(self):

        getaway = self.env['gateway_setup_giftdata'].sudo().search([('active','=',True)],limit=1)
        quota_url = getaway.quota_url
        rendered_token = getaway.api_token

        
        headers = {
          'Authorization': rendered_token
        }

        gift_value = {
            "phone" : 0,
        }

        try:
            response = requests.get(quota_url, headers=headers, data = gift_value).text
            resp = json.loads(response)
            return resp

        except Exception as e:
            return e

        raise Warning(response)

    def quota_action(self):
        response = self.cek_quota_link()
        expired_date = response['Data']['expired_date']
        quota = response['Data']['quota']
        self.expired = expired_date
        self.quota = quota
        vals = {
            'expired_date' : expired_date,
            'quota' : quota
        }
        resp = json.dumps(vals)

        # raise Warning(resp)