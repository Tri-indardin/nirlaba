from odoo import models, api, fields
from odoo.osv import osv
from datetime import datetime
from pytz import timezone
import time

class pgw_transaction (models.Model):
    _name        = 'pgw.transaction'
    _description = 'PGW Transaction Log'
    _rec_name = 'va_name'
    
    business_cycle = fields.Integer(string="Bussiness Cycle")
    rqtimestampinfo = fields.Datetime(string="Time Stamp Info")
    rptimestamp = fields.Datetime(string="Time Stamp")
    code = fields.Char(string="Bussiness Cycle", size=2)
    partner_id = fields.Char(string="Partner ID", size=64)
    account_no = fields.Char(string="Account Number", size=16)
    account_name = fields.Char(string="Account Name", size=64)
    signature = fields.Char(string="Signature", size=64)
    va_name = fields.Char(string="VA Name", size=64)
    resp_code = fields.Char(string="RESP Code", size=2)
    resp_message = fields.Char(string="RESP Message", size=2)
    billing_amount = fields.Float(string="Billing Amount")
    fee_amount = fields.Float(string="Fee Amount")
    net_amount = fields.Float(string="net_amount")
    currency_code = fields.Char(string="Currency Code", size=3)
    trace_no = fields.Char(string="Trace no", size=16)


