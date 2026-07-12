from odoo import tools, models, api, fields, _
from datetime import datetime
from pytz import timezone
import time
from odoo.exceptions import Warning, UserError

class Users_wil (models.Model):
    _inherit = 'res.users'

    wilayah = fields.Many2one('blog.blog',string="Wilayah")
    daerah = fields.Many2one('area.penyaluran.line',string="Daerah")
    device_token = fields.Char(string="Device Token")