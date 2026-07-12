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
from odoo.addons.portal.controllers.web import Home
from odoo.addons.website.controllers.main import QueryURL



import logging
import werkzeug

from odoo import http, _
from odoo.addons.auth_signup.models.res_users import SignupError
from odoo.addons.web.controllers.main import ensure_db, Home
from odoo.exceptions import UserError
from odoo.http import request
_logger = logging.getLogger(__name__)

from bs4 import BeautifulSoup


class Website_api(Home):
    @http.route('/banner_api', type='http', auth="public", website=True, content = 'noindex' , sitemap=False)
    def banner_api(self, **get):
        cr, uid, context = request.cr, request.uid, request.context
        programs = request.env['program.penyaluran'].sudo().search(
            [('state', '=', 'approved'), ('active', '=', True), ('showinslider', '=', True), ('akad_donasi_id', '=', 2)])

        program = []
        for pro in programs:
            html_page = pro.image_sm # urllib2.urlopen("http://imgur.com")
            if html_page is None:
                html_page = ""
            elif html_page == False:
                html_page = ""

            print(html_page)
            soup = BeautifulSoup(html_page)
            for img in soup.findAll('img'):
                data = {"image_url": str(http.request.env['ir.config_parameter'].get_param('web.base.url')) + str(img.get('src')),}
                program.append(data);

        return Response(json.dumps(program))

class AuthSignupHome_api(Home):
    @http.route('/register_users_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def register_users_api_view(self, **post):
        nama = post.get('nama') # program name
        login = post.get('email')
        phone = post.get('phone')
        email = post.get('email')

        user_vals = {
            'name': nama,
            'login': email,
            'password': 'P4ssw0rd',
            'phone': phone,
            'email': email,
            'share': True,
            'active': True,
            'employee': False,
            'tz': 'Asia/Jakarta',
            'sale_team_id' : '',
        }
        
        emails = request.env['res.users'].sudo().search([('email','=',email)])
        if not emails :
            users = request.env['res.users'].sudo().create(user_vals)

        # return http.local_redirect('http://matahatimu.org/' )


    @http.route('/list_users_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def list_users_api_view(self, **post):
        email = post.get('email')
        password = post.get('password')
        db = 'zisindosat'

        uid = request.session.authenticate(db, email, password)
        if not uid:
            data = {"login":'false',}
            return Response(json.dumps(data))
        else :
            users = request.env['res.users'].sudo().search([('id','=',uid)])
            program = []
            data = {"uid": uid,
                    "name": users.name,
                    "email": users.email,
                    "phone": users.phone,
                    "mobile": users.mobile,
                    "street": users.street,
                    "zip": users.zip,
                    }

            program.append(data);
            return Response(json.dumps(program))

    @http.route('/api/v1/list_users', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def api_v1_list_users_view(self, **post):
        token = post.get('token')
        program = []
        if token :
            users = request.env['res.users'].sudo().search([('device_token','=',token)])
            for user in users :
                data = ""
                data = {"name": user.name,
                        "email": user.email,
                        "phone": user.phone,
                        "mobile": user.mobile,
                        "street": user.street,
                        "zip": user.zip,
                        }

                program.append(data);
        return Response(json.dumps(program))

    @http.route('/edit_users_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def edit_users_api_view(self, **post):
        email = post.get('email')
        password = post.get('password')
        db = 'zisindosat'
        name = post.get('name')
        phone = post.get('phone')

        uid = request.session.authenticate(db, email, password)
        if not uid:
            data = {"login":'false',}
            return Response(json.dumps(data))
        else :
            hasil = {"result":'fail',}
            users = request.env['res.users'].sudo().search([('id','=',uid)])
            program = []
            if name and phone :
                data = {"name": name,"phone": phone,}
                user_write = users.write(data)
                hasil = {"result":'updated',}
            else :
                if name :
                    data = {"name": name,}
                    user_write = users.write(data)
                    hasil = {"result":'updated',}
                if phone :
                    data = {"name": name,}
                    user_write = users.write(data)
                    hasil = {"result":'updated',}


            return Response(json.dumps(hasil))

    @http.route('/api/v1/edit_users', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def api_v1_users_view(self, **post):
        token = post.get('token')
        name = post.get('name')
        phone = post.get('phone')

        hasil = {"result":'fail',}
        users = request.env['res.users'].sudo().search([('device_token','=',token)])
        if users :
            program = []
            if name :
                data = {"name": name,}
                user_write = users.write(data)
                hasil = {"result":'updated',}
            if phone :
                data = {"name": name,}
                user_write = users.write(data)
                hasil = {"result":'updated',}


        return Response(json.dumps(hasil))

    @http.route('/api/v1/change_password', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def api_v1_change_password_view(self, **post):
        token = post.get('token')
        old_password = post.get('old_password')
        new_password = post.get('new_password')

        hasil = {"result":'fail',}
        db = 'zisindosat'
        email = ''
        users = request.env['res.users'].sudo().search([('device_token','=',token)])
        for user in users :
            email = user.email

        uid = request.session.authenticate(db, email, old_password)
        if uid and new_password:
            data = {"password": new_password,}
            user_write = users.write(data)
            hasil = {"result":'updated',}

        return Response(json.dumps(hasil))