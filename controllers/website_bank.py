from odoo import http
from odoo.osv import osv
from odoo import models,fields,tools, api, _
from odoo.http import request
import requests


class Website_bank_transfer (http.Controller):
    @http.route('/bank_transfer', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def bank_transfer_view(self, **post):

        bank = request.env['res.bank'].sudo().search([('active','=','1')])
        bank_metoda = request.env['bank.metoda'].sudo().search([])
        return request.render('ekoziska.bank_transfer_page', 
                {
                    'banks':bank,
                    'bank_metodas':bank_metoda,
                }
            )

