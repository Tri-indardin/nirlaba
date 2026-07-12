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
import pytz
import babel.dates
from collections import OrderedDict
import itertools


import logging
import werkzeug

from odoo import http, _
from odoo.addons.auth_signup.models.res_users import SignupError
from odoo.addons.web.controllers.main import ensure_db, Home
from odoo.exceptions import UserError
from odoo.http import request
_logger = logging.getLogger(__name__)

from bs4 import BeautifulSoup
# import urllib2
# import re

class Website(Home):

    @http.route('/', type='http', auth="public", website=True)
    def index(self, **kw):
        cr, uid, context = request.cr, request.uid, request.context

        curr_user = request.env.user;
        currencies = request.env['res.currency'].sudo().search([('active','=','1')])
        users = request.env['res.users'].sudo().search([('wilayah','!=', False)])
        arr_wil =[]
        for wil in users :
            arr_wil.append(wil.wilayah.id)

        jml_penyaluran = request.env['program.penyaluran'].sudo().search([('state','=','approved'),'|','|','|',('akad_donasi_id.id','=',1),('akad_donasi_id.id','=',2),('akad_donasi_id.id','=',3),('akad_donasi_id.id','=',7)])
        program_penyaluran = request.env['program.penyaluran'].sudo().search([('state','=','approved'),('showinfrontend','=',True),'|','|',('akad_donasi_id.id','=',1),('akad_donasi_id.id','=',2),('akad_donasi_id.id','=',3)], order='write_date desc')
        jml_program_penyaluran = request.env['program.penyaluran'].sudo().search([('state','=','approved'),('showinfrontend','=',True),'|','|',('akad_donasi_id.id','=',1),('akad_donasi_id.id','=',2),('akad_donasi_id.id','=',3)])
        main_slider = request.env['program.penyaluran'].sudo().search([('state','=','approved'),('showinslider','=',True),'|','|',('akad_donasi_id.id','=',1),('akad_donasi_id.id','=',2),('akad_donasi_id.id','=',3)])
        donasis = request.env['donasi'].sudo().search([('state','=','paid'),'|','|','|',('akad_donasi_id.id','=',1),('akad_donasi_id.id','=',2),('akad_donasi_id.id','=',3),('akad_donasi_id.id','=',7)])
        
        jml_penyaluran_qurban = request.env['program.penyaluran'].sudo().search([('state','=','approved'),('akad_donasi_id.id','=',7)])
        program_penyaluran_qurban = request.env['program.penyaluran'].sudo().search([('state','=','approved'),('showinfrontend','=',True),('akad_donasi_id.id','=',7)])
        jml_program_penyaluran_qurban = request.env['program.penyaluran'].sudo().search([('state','=','approved'),('showinfrontend','=',True),('akad_donasi_id.id','=',7)])
        main_slider_qurban = request.env['program.penyaluran'].sudo().search([('state','=','approved'),('showinslider','=',True),('akad_donasi_id.id','=',7)])
        donasis_qurban = request.env['donasi'].sudo().search([('state','=','paid'),('akad_donasi_id.id','=',7)])

        ## blog = request.env['blog.post'].sudo().search([('website','=','zisindosat'),('active','=','1'),('website_published','=','1'),('blog_id','in',arr_wil)], limit=2, order="create_date desc")
        # blog = request.env['blog.post'].sudo().search([('website','=','zisindosat'),('active','=','1'),('website_published','=','1')], limit=2, order="create_date desc")
        blog = request.env['blog.post'].sudo().search([], limit=2, order="published_date desc")
        ## partner = request.env['ekoziska.tampilan.partner'].sudo().search([('active','=','1')])
        forum = request.env['forum.post'].sudo().search([('state','=','active')],limit=1)
        forum_list = request.env['forum.post'].sudo().search([('state','=','active')],limit=5)
        quota = request.env['program.quota'].sudo().search([('id','=', 1)])
        slides = request.env['slide.slide'].sudo().search([],limit=4 ,order='id desc')

        beasiswa_shows = request.env['res.company'].sudo().search([('beasiswa_show','=',True)],limit=1 ,order='id desc')
        qurban_shows = request.env['res.company'].sudo().search([('qurban_show','=',True)],limit=1 ,order='id desc')


        # cr.execute("SELECT COUNT(DISTINCT(donatur_id))as jml FROM donasi where state = 'paid' and akad_donasi_id <= 3")
        cr.execute("SELECT COUNT(DISTINCT(donatur_id))as jml FROM donasi where akad_donasi_id <= 3 or akad_donasi_id = 7")
        jml = 0;
        for res in cr.dictfetchall():
          jml_donasi = res['jml'];

        jml_penyaluran = len(jml_penyaluran);
        jml_program_penyaluran = len(jml_program_penyaluran);
 
        jml_penyaluran_qurban = len(jml_penyaluran_qurban);
        jml_program_penyaluran_qurban = len(jml_program_penyaluran_qurban);

        sum_donasi = 0;
        for don in donasis :
            sum_donasi += float(don.idr_nominal);
        sum_donasi = sum_donasi;

        sum_donasi_qurban = 0;
        for don in donasis_qurban :
            sum_donasi_qurban += float(don.idr_nominal);
        sum_donasi_qurban = sum_donasi_qurban;

        b = []
        m = 1
        while m <= jml_program_penyaluran :
            b.append(m)
            m += 3;

        c = []
        n = 1
        while n <= jml_program_penyaluran_qurban :
            c.append(n)
            n += 2;

        image_urls1 = []
        image_urls2 = []
        image = '';
        no = 1;
        for blo in blog :
            image = blo.image_url;
            image = image.replace('style="width: 100%;"', 'style="width: 165%;"')
            image = image.replace('class="img img-responsive"', 'class="img"')
            if no == 1 :
                image_urls1.append(image)
            if no == 2 :
                image_urls2.append(image)

            no += 1;

        values = {

            'jml_penyaluran':jml_penyaluran, 
            'program_penyaluran':program_penyaluran,
            'jml_program_penyaluran':jml_program_penyaluran,
            'main_slider':main_slider,
            'sum_donasi':sum_donasi, 

            'jml_penyaluran_qurban':jml_penyaluran_qurban, 
            'program_penyaluran_qurban':program_penyaluran_qurban,
            'jml_program_penyaluran_qurban':jml_program_penyaluran_qurban,
            'main_slider_qurban':main_slider_qurban,
            'sum_donasi_qurban':sum_donasi_qurban, 

            'jml_donasi':jml_donasi,
            'blog':blog,
            'image_urls1':image_urls1,
            'image_urls2':image_urls2,
            'loop_b':b,
            'loop_c':c,
            'forum':forum,
            'forum_list':forum_list,
            'beasiswa_shows':beasiswa_shows,
            'qurban_shows':qurban_shows,
            'quota':quota,
            'slides':slides,
        }

        company = request.env.user.company_id
        page_views = company.website_page_visit_count or 0
        page_views += 1
        request.session.update({'page_visit_counter': page_views})
         
        return request.render('ekoziska.homepage', values)


    _blog_post_per_page = 20
    _post_comment_per_page = 10


    



    # def nav_list_all(self, blog=None):
    #     dom = blog and [('blog_id', '=', blog.id)] or []
    #     if not request.env.user.has_group('website.group_website_designer'):
    #         dom += [('post_date', '<=', fields.Datetime.now())]
    #     groups = request.env['blog.post']._read_group_raw(
    #         dom,
    #         ['name', 'post_date'],
    #         groupby=["post_date"], orderby="post_date desc")
    #     for group in groups:
    #         (r, label) = group['post_date']
    #         start, end = r.split('/')
    #         group['post_date'] = label
    #         group['date_begin'] = start
    #         group['date_end'] = end

    #         locale = request.context.get('lang') or 'en_US'
    #         start = pytz.UTC.localize(fields.Datetime.from_string(start))
    #         tzinfo = pytz.timezone(request.context.get('tz', 'utc') or 'utc')

    #         group['month'] = babel.dates.format_datetime(start, format='MMMM', tzinfo=tzinfo, locale=locale)
    #         group['year'] = babel.dates.format_datetime(start, format='YYYY', tzinfo=tzinfo, locale=locale)

    #     return OrderedDict((year, [m for m in months]) for year, months in itertools.groupby(groups, lambda g: g['year']))

    # @http.route([
    #     '/blog',
    #     '/blog/page/<int:page>',
    # ], type='http', auth="public", website=True)
    # def blogs(self, page=1, **post):
    #     users = request.env['res.users'].sudo().search([('wilayah','!=', False)])
    #     arr_wil =[]
    #     for wil in users :
    #         arr_wil.append(wil.wilayah.id)

    #     date_begin = post.get('date_begin')
    #     date_end = post.get('date_end')
    #     cari = post.get('search')

    #     if not cari :
    #         cari = '%'

    #     Blog = request.env['blog.blog']
    #     blogs = Blog.search([('id','in',arr_wil)], limit=2)
    #     if len(blogs) == 1:
    #         return werkzeug.utils.redirect('/blog/%s' % slug(blogs[0]), code=302)

    #     BlogPost = request.env['blog.post']
    #     total = BlogPost.search([('blog_id','in',arr_wil)], count=True)

    #     # blog = request.env['blog.blog'].sudo().search([('id','in',arr_wil)])
    #     blog = request.env['blog.blog'].sudo().search([])
    #     blog_arr = request.env['blog.blog'].sudo().search([])

    #     pager = request.website.pager(
    #         url='/blog',
    #         total=total,
    #         page=page,
    #         step=self._blog_post_per_page,
    #     )

    #     if date_begin :
    #         # posts = BlogPost.search([('name','ilike',cari),('website','=','zisindosat'),('blog_id','in',arr_wil),('create_date','>=',date_begin),('create_date','<=',date_end)], offset=(page - 1) * self._blog_post_per_page, limit=self._blog_post_per_page)
    #         posts = BlogPost.search([('name','ilike',cari),('website','=','zisindosat'),('create_date','>=',date_begin),('create_date','<=',date_end)], offset=(page - 1) * self._blog_post_per_page, limit=self._blog_post_per_page)
    #     else :
    #         # posts = BlogPost.search([('name','ilike',cari),('website','=','zisindosat'),('blog_id','in',arr_wil)], offset=(page - 1) * self._blog_post_per_page, limit=self._blog_post_per_page)
    #         posts = BlogPost.search([('name','ilike',cari),('website','=','zisindosat')], offset=(page - 1) * self._blog_post_per_page, limit=self._blog_post_per_page)
        

    #     blog_url = QueryURL('', ['blog', 'tag'])

        # return request.render("website_blog.latest_blogs", {
        #     'blog': blog,
        #     'posts': posts,
        #     'pager': pager,
        #     'blog_url': blog_url,
        #     'nav_blog': self.nav_list_all(),
        # })

class AuthSignupHome(Home):
    @http.route()
    def web_login(self, *args, **kw):
        ensure_db()
        response = super(AuthSignupHome, self).web_login(*args, **kw)
        response.qcontext.update(self.get_auth_signup_config())
        if request.httprequest.method == 'GET' and request.session.uid and request.params.get('redirect'):
            # Redirect if already logged in and redirect param is present
            return http.redirect_with_hash(request.params.get('redirect'))
        return response

    @http.route('/web/signup', type='http', auth='public', website=True, sitemap=False)
    def web_auth_signup(self, *args, **kw):
        qcontext = self.get_auth_signup_qcontext()
        hasil = ''
        users = ''
        if 'error' not in qcontext and request.httprequest.method == 'POST':
            if qcontext['password'] == qcontext['confirm_password'] :
                groups = request.env['res.groups'].sudo().search([('name','=','Public')])
                action = request.env['ir.actions.actions'].sudo().search([('name','=','Website Homepage')])
                donatur = request.env['res.partner'].sudo().search([('email','=',qcontext['login'])])
                donatur_eksisting = True
                if (len(donatur) == 0 ):
                    user_vals = {
                        'name': qcontext['name'],
                        'login': qcontext['login'],
                        'password': qcontext['password'],
                        'phone': qcontext['phone'],
                        'email': qcontext['login'],
                        'share': True,
                        'active': True,
                        'employee': False,
                        'tz': 'Asia/Jakarta',
                        'action_id': action[0].id,
                        'sale_team_id' : '',
                    }
                    users = request.env['res.users'].sudo().create(user_vals)
                    # qcontext["error"] = _("Registration Success.")
                    hasil = " \
                            </br> \
                            <div> \
                                <center> \
                                    <p>Registrasi Berhasil</br></br> \
                                    <div style='text-align: center;margin:0 5px 10px 0;'> \
                                        <a href='/' style='background: #f0ba30;color: #ffffff;text-decoration: none !important;font-size: 13px;-moz-border-radius: 50px;border-radius: 50px;padding: 15px 40px;'>Home</a> \
                                    </div> \
                                </center> \
                            </div>";

                    donatur_eksisting = False
                else :
                    qcontext["error"] = _("Another user is already registered using this email address.")
            else :
                qcontext["error"] = _("Wrong confirm password.")

        response = request.render('auth_signup.signup', qcontext)
        response.headers['X-Frame-Options'] = 'DENY'

        if users :
            return hasil
        else :
            return response

    @http.route('/web/reset_password', type='http', auth='public', website=True, sitemap=False)
    def web_auth_reset_password(self, *args, **kw):
        qcontext = self.get_auth_signup_qcontext()

        if not qcontext.get('token') and not qcontext.get('reset_password_enabled'):
            raise werkzeug.exceptions.NotFound()

        if 'error' not in qcontext and request.httprequest.method == 'POST':
            try:
                if qcontext.get('token'):
                    self.do_signup(qcontext)
                    return super(AuthSignupHome, self).web_login(*args, **kw)
                else:
                    login = qcontext.get('login')
                    assert login, _("No login provided.")
                    _logger.info(
                        "Password reset attempt for <%s> by user <%s> from %s",
                        login, request.env.user.login, request.httprequest.remote_addr)
                    request.env['res.users'].sudo().reset_password(login)
                    qcontext['message'] = _("An email has been sent with credentials to reset your password")
            except UserError as e:
                qcontext['error'] = e.name or e.value
            except SignupError:
                qcontext['error'] = _("Could not reset your password")
                _logger.exception('error when resetting password')
            except Exception as e:
                qcontext['error'] = str(e)

        response = request.render('auth_signup.reset_password', qcontext)
        response.headers['X-Frame-Options'] = 'DENY'
        return response

    def get_auth_signup_config(self):
        """retrieve the module config (which features are enabled) for the login page"""

        get_param = request.env['ir.config_parameter'].sudo().get_param
        return {
            'signup_enabled': get_param('auth_signup.allow_uninvited') == 'True',
            'reset_password_enabled': get_param('auth_signup.reset_password') == 'True',
        }

    def get_auth_signup_qcontext(self):
        """ Shared helper returning the rendering context for signup and reset password """
        qcontext = request.params.copy()
        qcontext.update(self.get_auth_signup_config())
        if not qcontext.get('token') and request.session.get('auth_signup_token'):
            qcontext['token'] = request.session.get('auth_signup_token')
        if qcontext.get('token'):
            try:
                # retrieve the user info (name, login or email) corresponding to a signup token
                token_infos = request.env['res.partner'].sudo().signup_retrieve_info(qcontext.get('token'))
                for k, v in token_infos.items():
                    qcontext.setdefault(k, v)
            except:
                qcontext['error'] = _("Invalid signup token")
                qcontext['invalid_token'] = True
        return qcontext

    def do_signup(self, qcontext):
        """ Shared helper that creates a res.partner out of a token """
        values = { key: qcontext.get(key) for key in ('login', 'name', 'password') }
        if not values:
            raise UserError(_("The form was not properly filled in."))
        if values.get('password') != qcontext.get('confirm_password'):
            raise UserError(_("Passwords do not match; please retype them."))
        supported_langs = [lang['code'] for lang in request.env['res.lang'].sudo().search_read([], ['code'])]
        if request.lang in supported_langs:
            values['lang'] = request.lang
        self._signup_with_values(qcontext.get('token'), values)
        request.env.cr.commit()

    def _signup_with_values(self, token, values):
        db, login, password = request.env['res.users'].sudo().signup(values, token)
        request.env.cr.commit()     # as authenticate will use its own cursor we need to commit the current transaction
        uid = request.session.authenticate(db, login, password)
        if not uid:
            raise SignupError(_('Authentication Failed.'))

    @http.route('/my/donate/', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def my_donate_page(self, **post):
        j = request.env['jam.class']
        curr_user = request.env.user;
        donasis = request.env['donasi'].sudo().search([('email_donatur','ilike',curr_user.email),'|','|',('akad_donasi_id.id','=',1),('akad_donasi_id.id','=',2),('akad_donasi_id.id','=',3)])
        return request.render('ekoziska.donatur_page', {
            'donasis': donasis, 
            'curr_user': curr_user, 
            'jam': j.jam,
            })

    @http.route('/my/iuran/', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def my_iuran_page(self, **post):
        j = request.env['jam.class']
        curr_user = request.env.user;
        iurans = request.env['donasi'].sudo().search([('email_donatur','ilike',curr_user.email),('akad_donasi_id.id','=',5)])
        return request.render('ekoziska.my_iuran_page', {
            'iurans': iurans, 
            'curr_user': curr_user, 
            'jam': j.jam,
            })

    @http.route('/my/tabungan/', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def my_tabungan_page(self, **post):
        j = request.env['jam.class']
        curr_user = request.env.user;
        tabungans = request.env['donasi'].sudo().search([('email_donatur','ilike',curr_user.email),('akad_donasi_id.id','=',8)])
        return request.render('ekoziska.my_tabungan_page', {
            'tabungans': tabungans, 
            'curr_user': curr_user, 
            'jam': j.jam,
            })


    @http.route('/my/member/', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def my_member_page(self, **post):
        j = request.env['jam.class']
        curr_user = request.env.user;
        members = request.env['member.register'].sudo().search([('email','ilike',curr_user.email)])
        return request.render('ekoziska.anggota_page', {
            'members': members, 
            'curr_user': curr_user, 
            'jam': j.jam,
            })
