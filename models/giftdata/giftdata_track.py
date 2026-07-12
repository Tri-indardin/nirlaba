import logging
from odoo import api, fields, models, tools
_logger = logging.getLogger(__name__)
class giftdata_track(models.Model):
    _name = "giftdata_track"

    gateway_id = fields.Many2one('gateway_setup_giftdata', string='GateWay')
    model_id = fields.Char('Model')
    mobile_no = fields.Char('Mobile No.')
    response_id = fields.Char('Response')

    @api.model
    def giftdata_track_create(self, gateway_id, transaction_id, rendered_mobile_to, response):
        value = {
            'gateway_id': gateway_id,
            'model_id': transaction_id,
            'mobile_no': rendered_mobile_to,
            'response_id': response,
        }
        track_id = self.create(value)

