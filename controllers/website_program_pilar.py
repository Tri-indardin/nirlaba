from odoo import http
from odoo.osv import osv
from odoo import models, api
from odoo.http import request
import time
from datetime import datetime
from pytz import timezone
from odoo.http import Response
from bs4 import BeautifulSoup
import json
# from odoo.addons.http_routing.models.ir_http import slug, unslug
from odoo.addons.http_routing.models.ir_http import slugify, unslug
from odoo.tests.common import BaseCase

class Website_Program_Pilar (http.Controller):

    @http.route(['/pilar/<int:id>/', '/pilar/<int:id>/page/<int:page>', '/pilar/<int:id>/<string:wilayah_nm>', '/pilar/<int:id>/<string:wilayah_nm>/page/<int:page>',], type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def program_pilar_page(self, id, wilayah_nm=None, page=1, **post):
        _item_per_page = 10
        # j = request.env['jam.class']

        wil = request.env['area.penyaluran'].sudo().search([('name','=',wilayah_nm)], order="id",limit=1)
        wilayah = int(wil.id)


        if wil :
            domain = [('pilar_id', '=', int(id)), ('akad_donasi_id','=',2), ('active','=','1'), ('state', '=', 'approved'), ('activeweb', '=', '1'), ('wilayah_id','=', wilayah)]
            total = request.env['program.penyaluran'].sudo().search(domain,  count=True)
            pager = request.website.pager(
                        url="/pilar/%s/" % (id)+"/"+wilayah_nm,
                        total=total,
                        page=page,
                        step=_item_per_page,
                    )
        else :
            domain = [('pilar_id', '=', int(id)), ('akad_donasi_id','=',2), ('active','=','1'), ('state', '=', 'approved'), ('activeweb', '=', '1')]
            total = request.env['program.penyaluran'].sudo().search(domain,  count=True)
            pager = request.website.pager(
                url="/pilar/%s/" % (id),
                total=total,
                page=page,
                step=_item_per_page,
            )

        curr_user = request.env.user;
        pilar = request.env['ekoziska.pilar'].sudo().browse(id)


        programs = request.env['program.penyaluran'].sudo().search(domain, offset=(page - 1) * _item_per_page, limit=_item_per_page,order="wilayah_id asc")
        programs_all = request.env['program.penyaluran'].sudo().search([])
        wilayahs = request.env['area.penyaluran'].sudo().search([('active','=','1'),('wilayah','=','1')])
        return request.render('ekoziska.program_pilar_page', {
            'pager': pager,
            'pilar': pilar,
            'programs': programs,
            'programs_all': programs_all,
            'wilayahs': wilayahs,
            'curr_user': curr_user,
            # 'jam': j.jam,
            })

    @http.route('/program/<string:id>/', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def program_page(self, id, **post):
        # j = request.env['jam.class']
        curr_user = request.env.user;
        integer = ''
        try :
            integer = int(id)
        except:
            id = str(id)
            id = id.replace("-"," ")

        if integer :
            program = request.env['program.penyaluran'].sudo().browse(int(id))
            # [print('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',a.name) for a in program]
            donaturs = request.env['donasi'].sudo().search([('state','=','paid'),('program_penyaluran_id.id', '=', int(id))])
        else:
            program = request.env['program.penyaluran'].sudo().search([('name','ilike',id)],limit=1, order = 'id asc')
            # [print('yyyyyyyyyyyyyyyyyyyyyyyyyyyyyy',a.name) for a in program]
            donaturs = request.env['donasi'].sudo().search([('state','=','paid'),('program_penyaluran_id.name', 'ilike', id)],limit=1, order = 'id asc')

        program_list = request.env['program.penyaluran'].sudo().search([('active', '=', True),('state', '=', 'approved')])        

        donatur = []
        jml_donatur = 0;
        for don in donaturs :
            nominal = int(float(don.nominal));
            data = {
                "id": str(don.id),
                "name": str(don.donatur_id.name),
                "nominal": str(nominal),
                "mata_uang": str(don.mata_uang.name),
                "tanggal_bayar": str(don.tanggal_bayar),
            }
            donatur.append(data);
            jml_donatur += 1;

        quota = request.env['program.quota'].sudo().search([('id','=', 1)])
        

        return request.render('ekoziska.program_page', {
            'program_list': program_list, 
            'program': program, 
            'donatur': donatur, 
            'curr_user': curr_user, 
            # 'jam': j.jam,
            'jml_donatur': jml_donatur,
            'quota':quota,
            })

    @http.route(['/program/<string:id>/donasi/', '/blog/program/<int:id>/donasi/'], type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def program_donasi_page(self, id, **post):

        integer = ''
        try :
            integer = int(id)
        except:
            id = str(id)
            id = id.replace("-"," ")

        if integer :
            program = request.env['program.penyaluran'].sudo().browse(int(id))
            program_penyaluran = request.env['program.penyaluran'].sudo().search([('id', '=', int(id)),('active','=','1')])
        else :
            program = request.env['program.penyaluran'].sudo().search([('name','ilike',id)],limit=1, order = 'id asc')
            program_penyaluran = request.env['program.penyaluran'].sudo().search([('name','ilike',id),('active','=','1')],limit=1, order = 'id asc')

        # print('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',program.akad_donasi_id.name)
        jenis_donasi = program.akad_donasi_id.name

        akad_donasis = request.env['akad.donasi'].sudo().search([('id','=', program.akad_donasi_id.id),('active','=','1')])
        # akad_donasis = request.env['akad.donasi'].sudo().search([('name','ilike','Crowd Funding'),('active','=','1')])
        # j = request.env['jam.class']
        curr_user = request.env.user;
        currencies = request.env['res.currency'].sudo().search([('active','=','1')])
        metoda_default = request.env['metoda.pembayaran'].sudo().search([('active','=',True),('penerima_bank','=',True),('default','=',True)],limit=1)
        banks = request.env['res.bank'].sudo().search([('active','=','1'),('metoda_id.id','=', metoda_default.id),('akad_donasi_id.name','=', jenis_donasi)])

        metoda_pembayarans = request.env['metoda.pembayaran'].sudo().search([('active','=',True),('penerima_bank','=',True)])
        tampilan = request.env['ekoziska.tampilan.website'].sudo().search([('name','=','donasi_page'), ('active','=','1')],order="id asc")
        alokasi_donasi = request.env['ekoziska.alokasi.donasi'].sudo().search([('active','=','1')])
        
        area_penyaluran = request.env['area.penyaluran'].sudo().search([('id', '=', program.wilayah_id.id),('active','=','1')])
        kurban_ref = request.env['ekoziska.kurban'].sudo().search([('active','=','1')], order="name")
        # bentuk_kurban = request.env['ekoziska.bentuk.kurbanline'].sudo().search([('country_id.id','=',program.country_id.id)])
        return request.render('ekoziska.program_donasi_page', {
            'program': program,
            'akad_donasis': akad_donasis,
            'alokasi_donasies': alokasi_donasi,
            'currencies': currencies,
            'banks': banks,
            'metoda_pembayarans': metoda_pembayarans,
            'program_penyaluran': program_penyaluran,
            'curr_user': curr_user, 
            # 'jam': j.jam,
            'kurban_ref': kurban_ref,
            # 'bentuk_kurban': bentuk_kurban,
            })

    @http.route(['/program_all/','/program_all/page/<int:page>', '/program_all/<string:wilayah_nm>', '/program_all/<string:wilayah_nm>/page/<int:page>',], type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def list_program_page(self, wilayah_nm=None, page=1, **post):
        _item_per_page = 10
        # j = request.env['jam.class']

        wil = request.env['area.penyaluran'].sudo().search([('name','=',wilayah_nm)], order="id",limit=1)
        wilayah = int(wil.id)


        if wil :
            domain = [('active','=','1'), ('state', '=', 'approved'), ('activeweb', '=', '1'), ('wilayah_id','=', wilayah)]
            total = request.env['program.penyaluran'].sudo().search(domain,  count=True)
            pager = request.website.pager(
                        url="/program_all/"+wilayah_nm,
                        total=total,
                        page=page,
                        step=_item_per_page,
                    )
        else :
            domain = [('active','=','1'), ('state', '=', 'approved'), ('activeweb', '=', '1')]
            total = request.env['program.penyaluran'].sudo().search(domain,  count=True)
            pager = request.website.pager(
                        url="/program_all",
                        total=total,
                        page=page,
                        step=_item_per_page,
                    )

        curr_user = request.env.user;
        pilars = request.env['ekoziska.pilar'].sudo().search([])
        
        

        programs = request.env['program.penyaluran'].sudo().search(domain, offset=(page - 1) * _item_per_page, limit=_item_per_page,order="wilayah_id asc")
        wilayahs = request.env['area.penyaluran'].sudo().search([('active','=','1'),('wilayah','=','1')], order="kode")
        wilayahs_n = request.env['area.penyaluran'].sudo().search([], order="id",limit=1)
        return request.render('ekoziska.program_all_page', {
            'pager': pager,
            'pilar': pilars,
            'programs': programs, 
            'wilayahs': wilayahs,  
            'wilayahs_n': wilayahs_n,  
            'curr_user': curr_user, 
            # 'jam': j.jam,
            })


    ('wilayah_id')
    @http.route('/add_program', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def add_program_page(self, page=1, **post):
        _item_per_page = 50
        # j = request.env['jam.class']
        curr_user = request.env.user;
        pilars = request.env['ekoziska.pilar'].sudo().search([])
        domain = [('state', '=', 'approved')]
        total = request.env['program.penyaluran'].sudo().search(domain,  count=True)
        pager = request.website.pager(
            url="/add_program",
            total=total,
            page=page,
            step=_item_per_page,
        )

        programs = request.env['program.penyaluran'].sudo().search(domain, offset=(page - 1) * _item_per_page, limit=_item_per_page)
        wilayahs = request.env['area.penyaluran'].sudo().search([], order="kode")
        return request.render('ekoziska.tambah_program', {
            'pager': pager,
            'pilar': pilars,
            'programs': programs, 
            'wilayahs': wilayahs,  
            'curr_user': curr_user, 
            # 'jam': j.jam,
            })

    @http.route(['/qurban_all/', '/qurban_all/page/<int:page>',], type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def list_qurban_page(self, page=1, **post):
        _item_per_page = 10
        # j = request.env['jam.class']
        curr_user = request.env.user;
        pilars = request.env['ekoziska.pilar'].sudo().search([])
        domain = [('akad_donasi_id','=',7), ('active','=','1'), ('state', '=', 'approved'), ('activeweb', '=', '1')]
        total = request.env['program.penyaluran'].sudo().search(domain,  count=True)
        pager = request.website.pager(
            url="/qurban_all",
            total=total,
            page=page,
            step=_item_per_page,
        )

        programs = request.env['program.penyaluran'].sudo().search(domain, offset=(page - 1) * _item_per_page, limit=_item_per_page,order="wilayah_id asc")
        wilayahs = request.env['area.penyaluran'].sudo().search([], order="kode")
        wilayahs_n = request.env['area.penyaluran'].sudo().search([], order="id",limit=1)
        return request.render('ekoziska.qurban_all_page', {
            'pager': pager,
            'pilar': pilars,
            'programs': programs, 
            'wilayahs': wilayahs,  
            'wilayahs_n': wilayahs_n,  
            'curr_user': curr_user, 
            # 'jam': j.jam,
            })
