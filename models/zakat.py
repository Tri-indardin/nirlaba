from odoo import models, api, fields
from odoo.osv import osv
from datetime import datetime
from pytz import timezone
import time

class Zakat_Component (models.Model):
    _name='ekoziska.zakat.component'
    _description='zakat component'
    _rec_name = 'name'
    
    name = fields.Char(string="Zakat Component")
    multiplier = fields.Float()
    zakat_component_id = fields.Many2one ('ekoziska.zakat', string='Zakat Component', store=True)
    active = fields.Boolean()


class Zakat (models.Model):
    _name='ekoziska.zakat'
    _description='zakat'
    _rec_name = 'name'
    
    name = fields.Char(string="Zakat Name")
    akad_donasi_id = fields.Many2one ('akad.donasi', string='Akad Donasi', store=True)
    zakat_component_ids = fields.One2many ('ekoziska.zakat.component', 'zakat_component_id', string='Zakat Component', store=True)
    zakat = fields.Float(string="Zakat %", default="2.5")
    nilai_nishab = fields.Integer(string="Nisab Zakat",  store=True)
    remark = fields.Char(String="Keterangan")
    active = fields.Boolean()

