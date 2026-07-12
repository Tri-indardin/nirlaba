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
from bs4 import BeautifulSoup


class Website_bank_transfer_api (http.Controller):
    @http.route('/bank_transfer_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def bank_transfer_api_view(self, **get):
        j = request.env['jam.class']
        curr_user = request.env.user;

        banks = request.env['bank.metoda'].sudo().search([])
        bank = []
        for pen in banks:
            image1 = str(pen.bank_logo)
            image1 = image1.replace("b'", "")
            image1 = image1.replace("'", "")

            data = {
                    "bank_id"        : str(pen.bank_id.id),
                    "bank_logo"      : str(image1),
                    "metoda_bayar"   : str(pen.metoda_bayar),
                    "diskripsi"      : pen.diskripsi,
                    "metoda_name"    : str(pen.metoda_id.name),
            }

            bank.append(data)
        return Response(json.dumps(bank))


    @http.route('/bank_transfer_mobile_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def bank_transfer_mobile_api_view(self, **get):
        j = request.env['jam.class']
        curr_user = request.env.user;

        bank_id = get.get('bank_id')
        if not bank_id:
            banks = request.env['bank.metoda'].sudo().search([])
        else:
            banks = request.env['bank.metoda'].sudo().search([('bank_id', '=', int(bank_id))])
        bank = []
        for pen in banks:
            image_html = pen.image  # urllib2.urlopen("http://imgur.com")

            if image_html is None:
                image_html = ""
            elif image_html == False:
                image_html = ""
            soup = BeautifulSoup(image_html)
            image_url = ""
            data = ""
            for img in soup.findAll('img'):
                if str(img.get('src')) is None:
                    data = ""
                else:
                    data = str(http.request.env['ir.config_parameter'].get_param('web.base.url')) + str(img.get('src'))
                    # data = str(img.get('src'))
                image_url = data
                image_url = image_url.replace('http://localhost:8069/', 'https://zisindosat.org/')
                image_url = image_url.replace('http://zisindosat.org/', 'https://zisindosat.org/')

            data = {
                    "bank_id"        : str(pen.bank_id.id),
                    "image"          : str(image_url),
                    "metoda_bayar"   : str(pen.metoda_bayar),
                    "diskripsi"      : pen.diskripsi,
            }

            bank.append(data)
        return Response(json.dumps(bank))
