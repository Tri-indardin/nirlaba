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



class Website_reg_donatur (http.Controller):
    @http.route('/pendaftaran_donatur', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def add_pendaftaran_page(self, page=1, **post):
        curr_user = request.env.user;
        donatur_reg = request.env['ekoziska.donatur_reg'].sudo().search([])
        return request.render('ekoziska.daftar_donatur', {
            'curr_user': curr_user, 
            'donatur_reg': donatur_reg, 
            })

