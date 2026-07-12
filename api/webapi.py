from odoo import http
from odoo.osv import osv
from odoo import models, api, _
from odoo.http import request
import time
from datetime import datetime
from pytz import timezone
from odoo.http import Response
from bs4 import BeautifulSoup
import json
import random

class WebAPI(http.Controller):
    @http.route('/login_api', type='http', auth="public", website=True, content = 'noindex' , sitemap=False)
    def login_api(self, **get):
        # /login_api?login=indardin@gmail.com&password=a&db=zisindosatsvr&token=qwertyuiop123456789
        cr, uid, context = request.cr, request.uid, request.context

        # token = request.params.get('token')
        token = 'qwertyuiop123456789'
        qcontext = []
        # if token == 'qwertyuiop123456789' :
        # uid = request.session.authenticate(request.params['db'], request.params['login'], request.params['password'])
        db = 'zisindosat'
        login = request.params['login']
        password = request.params['password']
        device_token = request.params['device_token']
        logins = request.env['res.users'].sudo().search([('login', '=', login), ('active', '=', True)])
        if logins:
            uid = request.session.authenticate(db, login, password)
            if uid is not False:
                logins = request.env['res.users'].sudo().search([('login', '=', login), ('active', '=', True)])
                token_val = {'device_token': device_token,}
                logins.write(token_val)
                qcontext.append(
                    {'code': 200, 'status': 'success', 'user': {
                        'name': logins[0].name,
                        'email': logins[0].email,
                        'phone': logins[0].phone,
                    }, 'token': token})
            else:
                qcontext.append({'code': 401, 'status': 'email or password incorrect', })
        else :
            qcontext.append({'code': 404, 'status': 'please create a new account', })

        return Response(json.dumps(qcontext))


    @http.route('/login_api_post', type='http', auth="public", csrf=False, website=True, content = 'noindex' , sitemap=False)
    def login_api_post(self, **post):
        # /login_api?login=indardin@gmail.com&password=a&db=zisindosatsvr&token=qwertyuiop123456789
        cr, uid, context = request.cr, request.uid, request.context

        # token = request.params.get('token')
        token = 'qwertyuiop123456789'
        qcontext = []
        # if token == 'qwertyuiop123456789' :
        # uid = request.session.authenticate(request.params['db'], request.params['login'], request.params['password'])
        db = 'zisindosat'
        login = post.get('login')
        password = post.get('password')
        device_token = post.get('token')
        logins = request.env['res.users'].sudo().search([('login', '=', login), ('active', '=', True)])
        if logins:
            uid = request.session.authenticate(db, login, password)
            if uid is not False:
                logins = request.env['res.users'].sudo().search([('login', '=', login), ('active', '=', True)])
                token_val = {'device_token': device_token,}
                logins.write(token_val)
                qcontext.append(
                    {'code': 200, 'status': 'success', 'user': {
                        'name': logins[0].name,
                        'email': logins[0].email,
                        'phone': logins[0].phone,
                    }, 'token': token})
            else:
                qcontext.append({'code': 401, 'status': 'email or password incorrect', })
        else :
            qcontext.append({'code': 404, 'status': 'please create a new account', })

        return Response(json.dumps(qcontext))


    @http.route('/register_api', type='http', auth="public", website=True, content = 'noindex' , sitemap=False)
    def register_api(self, **get):
        # register_api?name=tri&email=indard3@yahoo.com&password=a&phone=081296512614
        name = get.get('name')
        email = get.get('email')
        password = get.get('password')
        phone = get.get('phone')
        qcontext = []
        action = request.env['ir.actions.actions'].sudo().search([('name','=','Website Homepage')])
        donatur = request.env['res.partner'].sudo().search([('email','=',email)])
        donatur_eksisting = True
        if (len(donatur) == 0 ):
            user_vals = {
                'name': name,
                'email': email,
                'login': email,
                'password': password,
                'phone': phone,
                'share': True,
                'active': True,
                'employee': False,
                'tz': 'Asia/Jakarta',
                'action_id': action[0].id,
                'sale_team_id': '',
            }
            users = request.env['res.users'].sudo().create(user_vals)

            qcontext.append(
                {'code': 200, 'status': 'success', 'user': {
                    'name': name,
                    'email': email,
                    'phone': phone,
                }}
            )
            donatur_eksisting = False
        else :
            qcontext.append({'code': 403, 'status': 'email already exist',})

        return Response(json.dumps(qcontext))


    @http.route('/register_api_post', type='http', auth="public", csrf=False, website=True, content = 'noindex' , sitemap=False)
    def register_api_post(self, **post):
        # register_api?name=tri&email=indard3@yahoo.com&password=a&phone=081296512614
        name = post.get('name')
        email = post.get('email')
        password = post.get('password')
        phone = post.get('phone')
        qcontext = []
        action = request.env['ir.actions.actions'].sudo().search([('name','=','Website Homepage')])
        donatur = request.env['res.partner'].sudo().search([('email','=',email)])
        donatur_eksisting = True
        if (len(donatur) == 0 ):
            user_vals = {
                'name': name,
                'email': email,
                'login': email,
                'password': password,
                'phone': phone,
                'share': True,
                'active': True,
                'employee': False,
                'tz': 'Asia/Jakarta',
                'action_id': action[0].id,
                'sale_team_id': '',
            }
            users = request.env['res.users'].sudo().create(user_vals)

            qcontext.append(
                {'code': 200, 'status': 'success', 'user': {
                    'name': name,
                    'email': email,
                    'phone': phone,
                }}
            )
            donatur_eksisting = False
        else :
            qcontext.append({'code': 403, 'status': 'email already exist',})

        return Response(json.dumps(qcontext))

    def kutipan(self, _id):
        kutipan = request.env['kutipan'].sudo().search([('id','=', _id)])
        return kutipan

    @http.route('/kutipan_api', type='http', auth="public", website=True, content = 'noindex' , sitemap=False)
    def kutipan_api(self, **get):
        qcontext = []
        total = request.env['kutipan'].sudo().search([], limit = 1, order = "id desc")['id']
        # total = request.env['kutipan'].sudo().search_count([])

        kutipan = {}
        while not kutipan:
            id = random.randint(1, total)
            kutipan = self.kutipan(id)

        if (kutipan):
            qcontext.append({
                    'sumber': kutipan.name,
                    'kutipan': kutipan.kutipan
            })
        else :
            qcontext.append({})

        return Response(json.dumps(qcontext))