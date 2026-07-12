from odoo import tools, models, api, fields, _
from datetime import datetime
from pytz import timezone
import time
from odoo.exceptions import Warning, UserError
import requests

class Donatur (models.Model):
    _name='ekoziska.donatur_reg'
    _description='Pendaftaran donatur'
    _rec_name = 'name'
    _order = 'name'

    name = fields.Char(string="Nama", index=True)
    nik = fields.Char(string='NIK')
    alamat = fields.Text(string='Alamat')
    no_tlp = fields.Char(string='No HP / Telp')
    email  = fields.Char(string='Email')
    npwp = fields.Char(string='NPWP')
    pekerjaan = fields.Char(string='Pekerjaan')

class Prospek (models.Model):
    _name='ekoziska.prospek'
    _description='Daftar prospek'
    _rec_name = 'name'
    _order = 'name'

    name = fields.Char(string="Nama", index=True)
    number = fields.Char(string='Number')
    phone = fields.Char(string='Phone')
    operator_pre = fields.Char(string='Operator Pre')
    operator  = fields.Char(string='Operator')
 