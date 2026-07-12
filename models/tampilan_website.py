from odoo import models, api, fields
from odoo.osv import osv
from datetime import datetime
from pytz import timezone
import time

class Tampilan_Website (models.Model):
    _name='ekoziska.tampilan.website'
    _description='menampung tampilan website'
    _rec_name = 'name'
    
    name = fields.Char()
    tampilan = fields.Html()
    tampilan_atas = fields.Html()
    tampilan_tengah = fields.Html()
    tampilan_bawah = fields.Html()
    active = fields.Boolean()

class Tampilan_Website_Partner (models.Model):
    _name='ekoziska.tampilan.partner'
    _description='menampung tampilan partner'
    _rec_name = 'name'
    
    name = fields.Char(string="Name")
    logo = fields.Binary(string="Logo")
    # background = fields.Binary(string="Background")
    active = fields.Boolean()

