from odoo import http
from odoo.osv import osv
from odoo import models, api
from odoo.http import request
import time
from datetime import datetime
from pytz import timezone
from odoo.http import Response
import json


class Website_Hitung_Zakat (http.Controller):
    @http.route('/hitung_zakat', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def hitung_zakat_view(self, **post):
        j = request.env['jam.class']
        curr_user = request.env.user;
        tampilan = request.env['ekoziska.tampilan.website'].sudo().search([('name','=','hitung_zakat_page'), ('active','=','1')])
        zakat = request.env['ekoziska.zakat'].sudo().search([('active','=','1')])
        return request.render('ekoziska.hitung_nilai_zakat_page', {'zakat':zakat, 'tampil':tampilan, 'curr_user': curr_user, 'jam': j.jam})

    @http.route('/hitung_zakat_pop', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def hitung_zakat_pop_view(self, **post):
        curr_user = request.env.user;
        j = request.env['jam.class']
        tampilan = request.env['ekoziska.tampilan.website'].sudo().search([('name','=','hitung_zakat_page'), ('active','=','1')])
        zakat = request.env['ekoziska.zakat'].sudo().search([('active','=','1')])
        return request.render('ekoziska.hitung_nilai_zakat_pop_page', {'zakat':zakat, 'tampil':tampilan, 'curr_user': curr_user, 'jam': j.jam})

    @http.route('/hitung_zakat_matahatimu', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def hitung_zakat_pop_view(self, **post):
        curr_user = request.env.user;
        j = request.env['jam.class']
        tampilan = request.env['ekoziska.tampilan.website'].sudo().search([('name','=','hitung_zakat_page'), ('active','=','1')])
        zakat = request.env['ekoziska.zakat'].sudo().search([('active','=','1')])
        return request.render('ekoziska.hitung_nilai_zakat_matahatimu_page', {'zakat':zakat, 'tampil':tampilan, 'curr_user': curr_user, 'jam': j.jam})

