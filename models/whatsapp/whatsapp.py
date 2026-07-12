from odoo import tools, models, api, fields, _
from datetime import datetime
from pytz import timezone
import time
from odoo.exceptions import Warning, UserError

class whatsapp (models.Model):
    _name='zisindosat.whatsapp'
    _description='zisindosat whatsapp'
    _rec_name = 'name'
    
    name = fields.Char(string="Nama")
    whatsapp = fields.Text(string="whatsapp", size=140)
    active = fields.Boolean(string="Active")
