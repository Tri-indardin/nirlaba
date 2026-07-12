from odoo import tools, models, api, fields, _
from datetime import datetime
from pytz import timezone
import time
from odoo.exceptions import Warning, UserError

class sms (models.Model):
    _name='zisindosat.sms'
    _description='zisindosat SMS'
    _rec_name = 'name'
    
    name = fields.Char(string="Nama")
    sms = fields.Text(string="SMS", size=140)
    active = fields.Boolean(string="Active")
