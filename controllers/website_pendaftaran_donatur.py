from odoo import http
from odoo.osv import osv
from odoo import models,fields,tools, api, _
from odoo.http import request
import time
from datetime import datetime
from dateutil import parser
from dateutil.parser import parse

from pytz import timezone
from odoo.http import Response
# from openerp.osv.orm import except_orm
from datetime import datetime as date
import datetime
import requests
import json
import psycopg2 as p
import psycopg2.extras as e

class Jam (osv.Model):
    _name = "jam.class"

    def jam(self):
        fmt = "%Y-%B-%d %H:%M:%S"
        now_utc = datetime.now(timezone('UTC'))
        now_jakarta = now_utc.astimezone(timezone('Asia/Jakarta'))
        return now_jakarta.strftime(fmt)


class Website_Member (http.Controller):
    @http.route('/register_donatur', type='http', auth='public', methods=['POST'], csrf=False, website=True, content = 'noindex' , sitemap=False)
    def register_donatur(self, **post):
        
        curr_user = request.env.user

        name = post.get('name')
        nik = post.get('nik')
        alamat = post.get('alamat')
        no_tlp = post.get('no_tlp')
        email = post.get('email')
        npwp = post.get('npwp')
        pekerjaan = post.get('pekerjaan')

        virtual_vals = {
                'name': name,
                'nik': nik,
                'alamat': alamat,
                'no_tlp': no_tlp,
                'email': email,
                'npwp': npwp,
                'pekerjaan': pekerjaan,
            }

        donatur = request.env['ekoziska.donatur_reg'].sudo().create(virtual_vals)

        return request.render('ekoziska.donatur_confirm')


    @http.route('/donasi_konfirmasi', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def add_pendaftaran_page(self, page=1, **post):
        j = request.env['jam.class']
        curr_user = request.env.user;
        donatur_reg = request.env['ekoziska.donatur_reg'].sudo().search([])
        return request.render('ekoziska.donatur_confirm', {
            'curr_user': curr_user, 
            'jam': j.jam, 
            'donatur_reg': donatur_reg, 
            })
