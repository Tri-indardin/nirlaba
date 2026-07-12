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
# # from openerp.osv.orm import except_orm
from datetime import datetime as date
import datetime
import requests
import json
import psycopg2 as p
import psycopg2.extras as e
# from flask import redirect
import re
from odoo.exceptions import Warning, UserError


class Jam (osv.Model):
    _name = "jam.class"

    def jam(self):
        fmt = "%Y-%B-%d %H:%M:%S"
        now_utc = datetime.now(timezone('UTC'))
        now_jakarta = now_utc.astimezone(timezone('Asia/Jakarta'))
        return now_jakarta.strftime(fmt)


class Website_Donasi (http.Controller):
    @http.route('/donasi', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def donasi_view(self, **post):
        nilai_zakat = 0
        jenis_donasi = 'Zakat'
        donasi_sekarang = False
        akad = post.get('akad')

        if post:
            if akad == "Qurban" :
                akad_donasis = request.env['akad.donasi'].sudo().search([('name','=','Qurban'),('active','=','1')])
            else :
                nilai_zakat = post.get('nilai_zakat_0')
                donasi_sekarang = True
                akad_donasis = request.env['akad.donasi'].sudo().search([('name','=','Zakat'),('active','=','1')])
                
                if nilai_zakat :
                    nilai_zakat = nilai_zakat.replace('.', '')
        else:
            akad_donasis = request.env['akad.donasi'].sudo().search([('active','=','1'),('group','=','donasi')])

        j = request.env['jam.class']
        curr_user = request.env.user;
        currencies = request.env['res.currency'].sudo().search([('active','=','1')])
        metoda_default = request.env['metoda.pembayaran'].sudo().search([('active','=',True),('penerima_bank','=',True),('default','=',True)],limit=1)

        # banks = request.env['res.bank'].sudo().search([('active','=','1'),('active_va','=','1'),('metoda_id.id','=', metoda_default.name)])
        banks = request.env['res.bank'].sudo().search([('active','=','1'),('metoda_id.id','=', metoda_default.id),('akad_donasi_id.name','=', jenis_donasi)])

        # for i in banks :
        #     print('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',i.name,i.akad_donasi_id.name)

        metoda_pembayarans = request.env['metoda.pembayaran'].sudo().search([('active','=',True),('penerima_bank','=',True)])
        tampilan = request.env['ekoziska.tampilan.website'].sudo().search([('name','=','donasi_page'), ('active','=','1')],order="id asc")
        alokasi_donasi = request.env['ekoziska.alokasi.donasi'].sudo().search([('active','=','1')])
        # program_penyaluran = request.env['program.penyaluran'].sudo().search([('active','=','1'),('state','=','approved'),'|',('akad_donasi_id','=',2),('akad_donasi_id','=',1)])
        program_penyaluran = request.env['program.penyaluran'].sudo().search([('active','=','1'),('state','=','approved'),('akad_donasi_id','=',1)])
        program_infaq = request.env['program.penyaluran'].sudo().search([('active','=','1'),('state','=','approved'),('akad_donasi_id','=',2)])
        program_qurban = request.env['program.penyaluran'].sudo().search([('active','=','1'),('state','=','approved'),('akad_donasi_id','=',7)])
        area_penyaluran = request.env['area.penyaluran'].sudo().search([('active','=','1'),('wilayah','=','1')])
        area_penyaluran_line = request.env['area.penyaluran.line'].sudo().search([('active','=','1')])
        zakat_ref = request.env['ekoziska.zakat'].sudo().search([('active','=','1')])
        qurban_shows = request.env['res.company'].sudo().search([('qurban_show','=',True)],limit=1 ,order='id desc')
        # kurban_ref = request.env['ekoziska.kurban'].sudo().search([('active','=','1'),('wilayah_id.name','=','zisindosat PUSAT')], order="name")
        kurban_ref = request.env['ekoziska.kurban'].sudo().search([('active','=','1')], order="name")
        bentuk_kurban = request.env['ekoziska.bentuk.kurbanline'].sudo().search([])

        if (donasi_sekarang is True):
            return request.render('ekoziska.donasi_page', {'area_penyaluran':area_penyaluran,'area_penyaluran_line':area_penyaluran_line,'donasi_sekarang':donasi_sekarang,'jenis_donasi':jenis_donasi, 'nilai_zakat':nilai_zakat, 'tampil':tampilan, 'akad_donasis':akad_donasis , 'alokasi_donasies':alokasi_donasi, 'program_penyalurans':program_penyaluran, 'program_qurbans':program_qurban, 'currencies':currencies, 'banks':banks, 'metoda_pembayarans':metoda_pembayarans, 'curr_user': curr_user, 'jam': j.jam, 'zakat_ref': zakat_ref, 'kurban_ref': kurban_ref, 'bentuk_kurban': bentuk_kurban, 'program_infaq': program_infaq , 'qurban_shows': qurban_shows })
        else:
            return request.render('ekoziska.donasi_page', {'area_penyaluran':area_penyaluran,'area_penyaluran_line':area_penyaluran_line,'nilai_zakat':nilai_zakat,  'tampil':tampilan, 'akad_donasis':akad_donasis , 'alokasi_donasies':alokasi_donasi, 'program_penyalurans':program_penyaluran, 'program_qurbans':program_qurban, 'currencies':currencies, 'banks':banks, 'metoda_pembayarans':metoda_pembayarans, 'curr_user': curr_user, 'jam': j.jam, 'zakat_ref': zakat_ref, 'kurban_ref': kurban_ref, 'bentuk_kurban': bentuk_kurban, 'program_infaq': program_infaq,'qurban_shows': qurban_shows})

class Website_Donasi (http.Controller):
    @http.route('/donasi_pop', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def donasi_pop_view(self, **post):
        nilai_zakat = 0
        jenis_donasi = 'Zakat'
        donasi_sekarang = False
        akad = post.get('akad')

        if post:
            if akad == "Qurban" :
                akad_donasis = request.env['akad.donasi'].sudo().search([('name','=','Qurban'),('active','=','1')])
            else :
                nilai_zakat = post.get('nilai_zakat_0')
                donasi_sekarang = True
                akad_donasis = request.env['akad.donasi'].sudo().search([('name','=','Zakat'),('active','=','1')])
                if nilai_zakat :
                    nilai_zakat = nilai_zakat.replace('.', '')
        else:
            akad_donasis = request.env['akad.donasi'].sudo().search([('active','=','1'),('group','=','donasi')])

        j = request.env['jam.class']
        curr_user = request.env.user;
        currencies = request.env['res.currency'].sudo().search([('active','=','1')])
        metoda_default = request.env['metoda.pembayaran'].sudo().search([('active','=',True),('penerima_bank','=',True),('default','=',True)],limit=1)
        banks = request.env['res.bank'].sudo().search([('active','=','1'),('active_va','=','1'),('metoda_id.name','=', metoda_default.name)])
        metoda_pembayarans = request.env['metoda.pembayaran'].sudo().search([('active','=',True),('penerima_bank','=',True)])
        tampilan = request.env['ekoziska.tampilan.website'].sudo().search([('name','=','donasi_page'), ('active','=','1')],order="id asc")
        alokasi_donasi = request.env['ekoziska.alokasi.donasi'].sudo().search([('active','=','1')])
        program_penyaluran = request.env['program.penyaluran'].sudo().search([('active','=','1'),('state','=','approved'),('akad_donasi_id','=',1)])
        program_infaq = request.env['program.penyaluran'].sudo().search([('active','=','1'),('state','=','approved'),('akad_donasi_id','=',2)])
        program_qurban = request.env['program.penyaluran'].sudo().search([('active','=','1'),('state','=','approved'),('akad_donasi_id','=',7)])
        area_penyaluran = request.env['area.penyaluran'].sudo().search([('active','=','1'),('wilayah','=','1')])
        area_penyaluran_line = request.env['area.penyaluran.line'].sudo().search([('active','=','1')])
        zakat_ref = request.env['ekoziska.zakat'].sudo().search([('active','=','1')])
        # kurban_ref = request.env['ekoziska.kurban'].sudo().search([('active','=','1'),('wilayah_id.name','=','zisindosat PUSAT')], order="name")
        kurban_ref = request.env['ekoziska.kurban'].sudo().search([('active','=','1')], order="name")
        bentuk_kurban = request.env['ekoziska.bentuk.kurban'].sudo().search([])

        if (donasi_sekarang is True):
            return request.render('ekoziska.donasi_pop_page', {'area_penyaluran':area_penyaluran,'area_penyaluran_line':area_penyaluran_line,'donasi_sekarang':donasi_sekarang,'jenis_donasi':jenis_donasi, 'nilai_zakat':nilai_zakat, 'tampil':tampilan, 'akad_donasis':akad_donasis , 'alokasi_donasies':alokasi_donasi, 'program_penyalurans':program_penyaluran, 'program_qurbans':program_qurban, 'currencies':currencies, 'banks':banks, 'metoda_pembayarans':metoda_pembayarans, 'curr_user': curr_user, 'jam': j.jam, 'zakat_ref': zakat_ref, 'kurban_ref': kurban_ref, 'bentuk_kurban': bentuk_kurban, 'program_infaq': program_infaq})
        else:
            return request.render('ekoziska.donasi_pop_page', {'area_penyaluran':area_penyaluran,'area_penyaluran_line':area_penyaluran_line,'nilai_zakat':nilai_zakat,  'tampil':tampilan, 'akad_donasis':akad_donasis , 'alokasi_donasies':alokasi_donasi, 'program_penyalurans':program_penyaluran, 'program_qurbans':program_qurban, 'currencies':currencies, 'banks':banks, 'metoda_pembayarans':metoda_pembayarans, 'curr_user': curr_user, 'jam': j.jam, 'zakat_ref': zakat_ref, 'kurban_ref': kurban_ref, 'bentuk_kurban': bentuk_kurban, 'program_infaq': program_infaq})


class Website_Qurban (http.Controller):
    @http.route('/qurban', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def qurban_view(self, **post):
        nilai_zakat = 0
        jenis_donasi = 'Zakat'
        donasi_sekarang = False
        akad = post.get('akad')
        akad = "Qurban";

        if post:
            if akad == "Qurban" :
                akad_donasis = request.env['akad.donasi'].sudo().search([('name','=','Qurban'),('active','=','1')])
            else :
                nilai_zakat = post.get('nilai_zakat_0')
                donasi_sekarang = True
                akad_donasis = request.env['akad.donasi'].sudo().search([('name','=','Zakat'),('active','=','1')])
                if nilai_zakat :
                    nilai_zakat = nilai_zakat.replace('.', '')
        else:
            if akad == "Qurban" :
                akad_donasis = request.env['akad.donasi'].sudo().search([('name','=','Qurban'),('active','=','1')])
            else:
                akad_donasis = request.env['akad.donasi'].sudo().search([('active','=','1'),('group','=','donasi')])

        j = request.env['jam.class']
        curr_user = request.env.user;
        currencies = request.env['res.currency'].sudo().search([('active','=','1')])
        banks = request.env['res.bank'].sudo().search([('active','=','1'),('active_va','=','1')])
        metoda_pembayarans = request.env['metoda.pembayaran'].sudo().search([('active','=',True),('penerima_bank','=',True)])
        tampilan = request.env['ekoziska.tampilan.website'].sudo().search([('name','=','donasi_page'), ('active','=','1')],order="id asc")
        alokasi_donasi = request.env['ekoziska.alokasi.donasi'].sudo().search([('active','=','1')])
        program_penyaluran = request.env['program.penyaluran'].sudo().search([('active','=','1'),('state','=','approved'),('akad_donasi_id','=',2)])
        # program_qurban = request.env['program.penyaluran'].sudo().search([('active','=','1'),('state','=','approved'),('akad_donasi_id','=',7),('wilayah_id.name','=','zisindosat PUSAT')])
        program_qurban = request.env['program.penyaluran'].sudo().search([('active','=','1'),('state','=','approved'),('akad_donasi_id','=',7)])
        area_penyaluran = request.env['area.penyaluran'].sudo().search([('active','=','1')])
        area_penyaluran_line = request.env['area.penyaluran.line'].sudo().search([('active','=','1')])
        zakat_ref = request.env['ekoziska.zakat'].sudo().search([('active','=','1')])
        # kurban_ref = request.env['ekoziska.kurban'].sudo().search([('active','=','1'),('wilayah_id.name','=','zisindosat PUSAT')], order="name")
        kurban_ref = request.env['ekoziska.kurban'].sudo().search([('active','=','1')], order="name")
        bentuk_kurban = request.env['ekoziska.bentuk.kurban'].sudo().search([])

        if (donasi_sekarang is True):
            return request.render('ekoziska.qurban_page', {'area_penyaluran':area_penyaluran,'area_penyaluran_line':area_penyaluran_line,'donasi_sekarang':donasi_sekarang,'jenis_donasi':jenis_donasi, 'nilai_zakat':nilai_zakat, 'tampil':tampilan, 'akad_donasis':akad_donasis , 'alokasi_donasies':alokasi_donasi, 'program_penyalurans':program_penyaluran, 'program_qurbans':program_qurban, 'currencies':currencies, 'banks':banks, 'metoda_pembayarans':metoda_pembayarans, 'curr_user': curr_user, 'jam': j.jam, 'zakat_ref': zakat_ref, 'kurban_ref': kurban_ref, 'bentuk_kurban': bentuk_kurban})
        else:
            return request.render('ekoziska.qurban_page', {'area_penyaluran':area_penyaluran,'area_penyaluran_line':area_penyaluran_line,'nilai_zakat':nilai_zakat,  'tampil':tampilan, 'akad_donasis':akad_donasis , 'alokasi_donasies':alokasi_donasi, 'program_penyalurans':program_penyaluran, 'program_qurbans':program_qurban, 'currencies':currencies, 'banks':banks, 'metoda_pembayarans':metoda_pembayarans, 'curr_user': curr_user, 'jam': j.jam, 'zakat_ref': zakat_ref, 'kurban_ref': kurban_ref, 'bentuk_kurban': bentuk_kurban})


    @http.route('/pemberian_donasi/', type='http', auth='public', methods=['POST'], csrf=False, website=True, content = 'noindex' , sitemap=False)
    def pemberian_donasi(self, **post):
        j = request.env['jam.class']
        curr_user = request.env.user
        nominal = post.get('nominal')
        akad_donasi = post.get('akad_donasi')
        jenis_zakat = post.get('jenis_zakat')
        nama = post.get('nama')
        email = post.get('email')
        telepon = post.get('telepon')
        atas_nama = post.get('atas_nama')
        mata_uang = post.get('mata_uang')
        metoda_pembayaran = post.get('metoda_pembayaran')
        bank_tujuan = post.get('bank_tujuan')
        jemput_donasi = post.get('jemput_donasi')
        distribusi = post.get('distribusi')
        program_penyaluran = post.get('program_penyaluran')
        wilayah = post.get('wilayah')
        if akad_donasi == 'Qurban' :
            distribusi = post.get('distribusi_qurban')
            program_penyaluran = post.get('program_qurban')
            wilayah = post.get('wilayah_qurban')
        jns_qurban = post.get('jenis_kurban')
        product_qurban = post.get('product_qurban')
        jml_qurban = post.get('jumlah_kurban')
        btk_qurban = post.get('btk_qurban')

        # print('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_btk_qurban',btk_qurban);

        if product_qurban:
            product = request.env['ekoziska.kurban'].sudo().search([('product_hewan_ids.id','=',product_qurban)],limit=1)
            jns_qurban = product.name.id

        status_donasi = post.get('status_donasi')

        # if program_penyaluran :
        #     val_program_penyaluran = program_penyaluran.split(' - ')
        #     text_program_penyaluran = str(val_program_penyaluran[1])
        #     val_program_penyaluran = str(val_program_penyaluran[0])
        # else :
        #     val_program_penyaluran = '';
        #     text_program_penyaluran = '';

        nominal_min = 0
        if program_penyaluran:
            program = request.env['program.penyaluran'].sudo().search([('id','=',program_penyaluran),('active','=','1')])
            nominal_min = int(program.nominal_min);
            val_program_penyaluran = program.id
            text_program_penyaluran = program.name
        else :
            val_program_penyaluran = '';
            text_program_penyaluran = '';
           

        currency = request.env['res.currency'].sudo().search([('id','=',mata_uang),('active','=','1')])

        rate = 1;
        if currency.name  == 'IDR':
            rate = 1;
        if currency.name  == 'USD':
            rates = request.env['res.currency'].sudo().search([('active','=','1'),('name','=','IDR')])
            rate = rates.rate;

        idr_nominal = float(nominal) * float(rate);

        if int(idr_nominal) < int(nominal_min) :
                peringatan1 = " \
                </br> \
                <div> \
                    <center> \
                        <p><h2>Nilai minimum donasi Rp. " + str(nominal_min) + ".</br></h2> \
                        <p><a href='/web/session/logout?redirect=/donasi' title='Donasi'>Back</a> \
                    </center> \
                </div>";
                 
                return peringatan1

        pembayaran = request.env['metoda.pembayaran'].sudo().search([('id','=',metoda_pembayaran),('active','=','1')])
        bank_name = request.env['res.bank'].sudo().search([('id','=',bank_tujuan),('active','=','1'),('metoda_id.id','=',pembayaran.id)])

        if pembayaran.name == "Transfer Bank" :
            digit_rek = request.env['ir.sequence'].sudo().next_by_code('ekoziska.transfer.seq') or ' '
            nominal = str(int(nominal) + int(digit_rek))
            idr_nominal = float(idr_nominal) + float(digit_rek)


        no_virtual_account =''
        if pembayaran.name == "Virtual Account" :
            no_virtual_account = request.env['ir.sequence'].sudo().next_by_code('ekoziska.va.seq') or ' '
        
        donatur_vals = {
            'name': nama,
            'email': email,
            'mobile': telepon,
            'phone': telepon,
            'customer_rank': 1,
            'no_virtual_account': no_virtual_account,
        }
        groups = request.env['res.groups'].sudo().search([('name','=','Public')])
        action = request.env['ir.actions.actions'].sudo().search([('name','=','Website Homepage')])
        act =''
        for a in action:
            # print('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_action',a.id)
            act = a.id

        donatur = request.env['res.partner'].sudo().search([('email','=',donatur_vals['email'])],limit=1)
        donatur_eksisting = True
        if (len(donatur) == 0 ):
            donatur = request.env['res.partner'].sudo().create(donatur_vals)
            user_vals = {
                'name': nama,
                'login': email,
                'password': 'P4ssw0rd',
                'phone': telepon,
                'partner_id': donatur[0].id,
                'email': email,
                'share': True,
                'active': True,
                'employee': False,
                'tz': 'Asia/Jakarta',
                'action_id': act,
                'sale_team_id' : '',
            }
            users = request.env['res.users'].sudo().create(user_vals)
            donatur_eksisting = False
 
             
        val_akad_donasi = akad_donasi.split(' - ')
        # val_metoda_pembayaran = metoda_pembayaran.split(' - ')
        # val_metoda_pembayaran = int(str(val_metoda_pembayaran[0]))
        val_distribusi =  ''
        alokasi_donasi_id = ''
        if distribusi :
            val_distribusi = distribusi.split(' - ')
            alokasi_donasi_id = int(str(val_distribusi[0]))
            
        val_wilayah = wilayah

        if str(val_akad_donasi[0]) == 'Zakat' and jenis_zakat == '':
                peringatan2 = " \
                </br> \
                <div> \
                    <center> \
                        <p>Jenis zakat masih kosong</br> \
                        <p><a href='/web/session/logout?redirect=/donasi' title='Donasi'>Back</a> \
                    </center> \
                </div>";
                 
                return peringatan2
        
        
            
        nominal = int(str(nominal.replace(',','')))
        
        ad = request.env['akad.donasi'].sudo().search([('name','=',str(val_akad_donasi[0])),('active','=','1')])
        
        # rek = '';
        # rekening = {}
        # va = '';
        # if pembayaran.name == 'Transfer Bank' :
        #     rekening = request.env['akad.donasi.rekening'].sudo().search([('akad_donasi_id','=', ad.id ), ('bank_name', '=', bank_name.name), ('currency','=', currency.name), ('active','=','1') ])

        #     if not rekening :
        #         peringatan = " \
        #         </br> \
        #         <div> \
        #             <center> \
        #                 <p>Rekening Tidak ditemukan</br> \
        #                 <a href='/web/session/logout?redirect=/donasi' title='Donasi'>Back</a> \
        #             </center> \
        #         </div>";
                 
        #         return peringatan
        #     else :
        #         rek = rekening[0].id

        if bank_name.bic :
            bank_tujuan = bank_name.name +' ('+ bank_name.bic +')';
        if bank_name.bic_va :        
            va_bank_code = bank_name.bic_va;
        va_fee = bank_name.va_fee;
        va_akad_donasi = ad.va_code;
        va_phone = donatur['no_virtual_account']; #telepon;
        va = va_int = va_str = '';

        midtrans = bank_tujuan.lower().find("midtrans")
        if pembayaran.name == "Virtual Account" :
            if midtrans < 0:
                if va_bank_code and va_phone :
                    va = va_bank_code + ' ' + va_phone;
                    va_int = va_bank_code + va_phone;
                    va_str = str(va_int)

            nama_pemilik_rekening = 'zisindosat - ' + nama
        else :
            va_int = bank_name.rekening
            nama_pemilik_rekening = 'zisindosat'


        no_transaksi = request.env['ir.sequence'].sudo().next_by_code('ekoziska.donasi.seq') or ' '

        validity = pembayaran.transfer_validity;

        if (str(val_program_penyaluran)==''):
            donasi_vals = {
                'no_transaksi' : no_transaksi,
                'donatur_id': donatur[0].id,
                'akad_donasi_id': ad.id,
                'zakat_id': jenis_zakat,
                'metoda_pembayaran_id' : metoda_pembayaran,
                'nama' : nama,
                'atas_nama' : atas_nama,
                'bank_tujuan_id' : bank_tujuan,
                'nama_pemilik_rekening' : nama_pemilik_rekening,
                'akad_donasi_rekening_id' : va_int,
                'mata_uang' : mata_uang,
                'nominal': nominal,
                'rate': rate,
                'idr_nominal': idr_nominal,
                'va_fee': va_fee,
                'lokasi_jemput_zakat' : jemput_donasi,
                'alokasi_donasi_id' :   alokasi_donasi_id,
                'validity' : validity,
                'telepon_donatur': telepon,
                'source': 'zisindosat',
                'state' : 'draft',
                'jns_qurban': jns_qurban,
                'product_qurban': product_qurban,
                'jml_qurban': jml_qurban,
                'btk_qurban': btk_qurban,
            }
        else:
            if program.quota_id:
                pemberian = []
                quota = request.env['program.quota'].sudo().search([('id', '=', program.quota_id.id)])
                if quota.quota <= quota.quantity_donasi:
                    data = {
                        "code": 412,
                        "status": "Quota sudah habis."
                    }
                    pemberian.append(data);
                    return Response(json.dumps(pemberian))

            donasi_vals = {
                'no_transaksi' : no_transaksi,
                'donatur_id': donatur[0].id,
                'akad_donasi_id': ad.id,
                'zakat_id': jenis_zakat,
                'metoda_pembayaran_id' : metoda_pembayaran,
                'nama' : nama,
                'atas_nama' : atas_nama,
                'bank_tujuan_id' : bank_tujuan,
                'nama_pemilik_rekening': nama_pemilik_rekening,
                'akad_donasi_rekening_id' : va_int,
                'mata_uang' : mata_uang,
                'nominal': nominal,
                'rate': rate,
                'idr_nominal': idr_nominal,
                'va_fee': va_fee,
                'lokasi_jemput_zakat' : jemput_donasi,
                'alokasi_donasi_id' :   alokasi_donasi_id,
                'program_penyaluran_id': int(str(val_program_penyaluran)),
                'validity' : validity,
                'telepon_donatur': telepon,
                'source': 'zisindosat',
                'state' : 'draft',
                'jns_qurban': jns_qurban,
                'product_qurban': product_qurban,
                'jml_qurban': jml_qurban,
                'btk_qurban': btk_qurban,
            }

        donasis = request.env['donasi'].sudo().create(donasi_vals)
        curr_user = request.env.user
        nominal = post.get('nominal')
        akad_donasi = post.get('akad_donasi')
        jenis_zakat = post.get('jenis_zakat')
        nama = post.get('nama')
        email = post.get('email')
        telepon = post.get('telepon')
        atas_nama = post.get('atas_nama')
        mata_uang = post.get('mata_uang')
        metoda_pembayaran = post.get('metoda_pembayaran')
        bank_tujuan = post.get('bank_tujuan')
        jemput_donasi = post.get('jemput_donasi')
        distribusi = post.get('distribusi')
        program_penyaluran = post.get('program_penyaluran')
        status_donasi = post.get('status_donasi')
        
        virtual_vals = {
                'acc_number': va,
                'currency_id': mata_uang,
                'display_name': atas_nama,
                'bank_name': bank_name.name,
                'bank_id': bank_name.id,
                'bank_bic': bank_name.bic,
                'acc_type': 'bank',
                'partner_id': donatur[0].id,
                'sanitized_acc_number': va,
                'sequence': 1,
                'active': 1,
                # 'source': 'zisindosat'
            
            }

        partner_virtuals = request.env['res.partner.bank'].sudo().search([('sanitized_acc_number','=',va_str)])
        if not partner_virtuals : 
            virtuals = request.env['res.partner.bank'].sudo().create(virtual_vals)
 
        j = request.env['jam.class']
        curr_user = request.env.user;
        # validity = int(donasis.metoda_pembayaran_id.transfer_validity);
        # validity = 10;

        campaign_email = '';
        if donasis.program_penyaluran_id :
            campaign_emails = request.env['res.users'].sudo().search([('id','=',donasis.program_penyaluran_id.create_uid.id)])
            campaign_email = campaign_emails.email


        jm = j.jam
        jam = jm()
        tgl = datetime.datetime.strptime(jam, "%Y-%B-%d %H:%M:%S")
        tanggal_akhir_bayar_web = tgl + datetime.timedelta(hours=validity)

        tanggal_akhir_bayar_sms = tanggal_akhir_bayar_web # tgl + datetime.timedelta(days=2)
        tanggal_akhir_bayar_sms = tanggal_akhir_bayar_sms.strftime('%d %b %Y')

        jam = tgl + datetime.timedelta(hours=-7)  
        jam_end = jam + datetime.timedelta(hours=validity)
        telepon_donatur = donasis.telepon_donatur;
        email_donatur = donasis.email_donatur;

        program = request.env['program.penyaluran'].sudo().search(
            [('id', '=', donasis.program_penyaluran_id.id), ('active', '=', '1')])
        nominal_min = int(program.nominal_min);

        if program.quota_id:
            pemberian = []
            quota = request.env['program.quota'].sudo().search([('id', '=', program.quota_id.id)])
            if quota.quota <= quota.quantity_donasi:
                data = {
                    "code": 412,
                    "status": "Quota sudah habis."
                }
                pemberian.append(data);
                return Response(json.dumps(pemberian))

        # send SMS
        value = '{0:,}'.format(int(donasis.nominal))
        if akad_donasi == 'Qurban' :
            tanggal_akhir_bayar_sms = request.env['zisindosat.sms'].sudo().search([('name','=','qurban_end')])
            tanggal_akhir_bayar_sms = tanggal_akhir_bayar_sms.sms
            message = request.env['zisindosat.sms'].sudo().search([('name','=','qurban')])
            wa = request.env['zisindosat.whatsapp'].sudo().search([('name','=','qurban')])
        else :
            tanggal_akhir_bayar_sms = tanggal_akhir_bayar_web # tgl + datetime.timedelta(days=2)
            tanggal_akhir_bayar_sms = tanggal_akhir_bayar_sms.strftime('%d %b %Y')
            message = request.env['zisindosat.sms'].sudo().search([('name','=','donasi')])
            wa = request.env['zisindosat.whatsapp'].sudo().search([('name','=','donasi')])
        
        norek = str(donasis.akad_donasi_rekening_id) 
        if pembayaran.name == "Virtual Account" :   
            akad_donasi_rekening_id_text = norek[0:4] + "." + norek[4:8] + "." + norek[8:12] + "." + norek[12:16];
        else :
            akad_donasi_rekening_id_text = norek

        if pembayaran.name != "QR Code" :
            sms_message = message.sms + ' ' + str(currency.symbol) + ' ' + str(value) + ' ke ' + donasis.bank_tujuan_id + ' ' + akad_donasi_rekening_id_text + ' sebelum ' + str(tanggal_akhir_bayar_sms);
            wa_message = wa.whatsapp + ' ' + str(currency.symbol) + ' ' + str(value) + ' ke ' + donasis.bank_tujuan_id + ' ' + akad_donasi_rekening_id_text + ' sebelum ' + str(tanggal_akhir_bayar_sms);
        else :
            sms_message = message.sms + ' ' + str(currency.symbol) + ' ' + str(value) + ' ke ' + donasis.bank_tujuan_id + ' ' + ' sebelum ' + str(tanggal_akhir_bayar_sms);
            wa_message = wa.whatsapp + ' ' + str(currency.symbol) + ' ' + str(value) + ' ke ' + donasis.bank_tujuan_id + ' ' + ' sebelum ' + str(tanggal_akhir_bayar_sms);

        gateway_url_id = request.env['gateway_setup'].sudo().search([('active','=', True)],limit=1)
        send_url = gateway_url_id.gateway_url
        url = send_url.replace('{mobile}',telepon_donatur).replace('{message}',sms_message)
        try:
            status = requests.get(url).text
        except:
            pass

        # WhatsApp
        waurl = request.env['gateway_setup_whatsapp'].sudo().search([('active','=', True)],limit=1)
        wa_url = waurl.gateway_url_text
        rendered_token = waurl.api_token
        rendered_wa_to = telepon_donatur

        if rendered_wa_to:
            rendered_wa_to = re.sub(r' ', '', rendered_wa_to)
            if '+' in rendered_wa_to:
                rendered_wa_to = rendered_wa_to.replace('+', '')
            if '-' in rendered_wa_to:
                rendered_wa_to = rendered_wa_to.replace('-', '')

            if rendered_wa_to[0] == '0':
                rendered_wa_to = rendered_wa_to.replace('0', '62', 1)

            load1 = {"contacts":[{"phone": rendered_wa_to}],"message":wa_message}
            payload = json.dumps(load1)

            headers = {
              'Content-Type': 'application/json',
              'Accept': 'application/json',
              'Cookie': 'AWSALB=J1UIKWX8sNrlrWLSdc1HDF5ILqWPpFEjPfWv6bo2zrGfrAsaPbphSak+cVCpuYZp41HV/zXLslYLTIJbKg9QQpeLBbnfVbFxJhR7erk4IMIWA0Pu66gj4KmgxNv9; AWSALBCORS=J1UIKWX8sNrlrWLSdc1HDF5ILqWPpFEjPfWv6bo2zrGfrAsaPbphSak+cVCpuYZp41HV/zXLslYLTIJbKg9QQpeLBbnfVbFxJhR7erk4IMIWA0Pu66gj4KmgxNv9',
              'Authorization': rendered_token
            }
            try:
                response = requests.request("POST", wa_url, headers=headers, data = payload).text
            except:
                pass
            

        # send E-mail
        mails = request.env['mail.mail']
        mailing = request.env['mail.template'].sudo().search([('name','=','zisindosat')])
        test_emails = tools.email_split(email_donatur)
        bank_metodas = request.env['bank.metoda'].sudo().search([('bank_id','=',bank_name.id)])

        qr =''
        img = ''
        redirect = ''

        body_bank = []
        i = 0;
        body_pembayaran = "";
        for row in bank_metodas :
            html_bank = "<br/><br/>"+ row.metoda_bayar +"<br/>"+row.diskripsi;
            body_bank.append(html_bank);
            body_pembayaran += body_bank[i]
            i += 1;

        # body_pembayaran = body_bank[0] + body_bank[1] + body_bank[2];

        body_html = "<div style='font-size:13px;font-family:&quot;Lucida Grande&quot;, Helvetica, Verdana, Arial, sans-serif;color: rgb(51, 55, 58); font-family: &quot;Open Sans&quot;, Arial, sans-serif; font-size: 18px; margin: 0px; padding: 0px;'> \
                        <span>Assalamu'alaikum " + donasis.donatur_id.name +", terima kasih atas donasi anda"

        if donasis.program_penyaluran_id:
            body_html += " untuk campaign "+ donasis.program_penyaluran_id.name +".&nbsp;</span>"
        else:
            body_html += "."

        if pembayaran.name != "QR Code" :
            midtrans = donasis.bank_tujuan_id.lower().find("midtrans")
            if midtrans > 0:
                try:
                    cek_midtrans = request.env['midtrans.token'].sudo().search([('default','=',True)],limit=1)
                except:
                    cek_midtrans = ""

                if cek_midtrans :
                    token = request.env['midtrans.token'].sudo().search([('default','=',True)],limit=1)
                    send_url = token.gateway
                    authorization = token.authorization
                    base_url = request.env['ir.config_parameter'].sudo().get_param('web.base.url').rstrip('/')
                    callback_url = str(base_url)+str(token.callback_url)
                    bank_nm = bank_name.name.lower()

                    import_vals = {
                            "payment_type": "bank_transfer",
                            "transaction_details": {
                                "gross_amount": nominal,
                                "order_id": no_transaksi
                            },
                            "bank_transfer": {
                                    "enable_callback": True,
                                    "callback_url": callback_url,
                                    "bank": bank_nm
                            },
                            "customer_details": {
                                "first_name": nama,
                                "phone": telepon
                            },
                            "item_details": [
                            {
                               "id": "item01",
                               "price": nominal,
                               "quantity": 1,
                               "name": donasis.program_penyaluran_id.name
                            }
                           ]
                        }

                    payload = json.dumps(import_vals)

                    headers = {
                      'Accept': 'application/json',
                      'Content-Type': 'application/json',
                      'Authorization': authorization
                    }
                    # print("================================",payload)
                    try:
                        response = requests.post(send_url, headers=headers, data = payload)
                        res = response.json()
                        # print("---------------- res: ",res)
                        if res['status_code'] == '402':
                            raise Warning(_(res['status_message']))
                        else :
                            try :
                                norek = res["va_numbers"][0]["va_number"]
                            except:
                                norek = res['permata_va_number']

                            akad_donasi_rekening_id_text = norek[0:4] + "." + norek[4:8] + "." + norek[8:12] + "." + norek[12:16];

                            body_html +=    "<br/> \
                                                <span>Mohon segera transfer sebelum:</span> \
                                                <br/>\
                                                <span><b style='font-weight:bold;margin: 0px; padding: 0px;'> "+ tanggal_akhir_bayar_sms +" </b></span> \
                                                <br/> \
                                                <blockquote style='border-style:none none none solid;padding:9px 18px 9px 18px;border-left-color:rgb(249, 249, 249);border-left-width:5px;font-size:16.25px;margin-bottom: 0px; margin-left: 40px; padding: 0px; border: 4px none rgb(246, 246, 246);'></blockquote> \
                                                <b></b> \
                                            </div> \
                                            <h2 style='margin:18px 0 9px 0;font-size:20px;color:inherit;line-height:1.1;font-weight:bold;font-family: proxima-nova, HelveticaNeue-Light, &quot;Helvetica Neue Light&quot;, &quot;Helvetica Neue&quot;, Helvetica, Arial, &quot;Lucida Grande&quot;, sans-serif; line-height: 1.4; color: rgb(48, 55, 61); font-weight: 500; font-size: 30px; margin: 0px 0px 25px; padding: 0px;'> \
                                                <b style='font-weight:bold;color: rgba(0, 0, 0, 0.87); font-family: &quot;Open Sans&quot;, Arial, sans-serif; margin: 0px; padding: 0px;'>Lakukan Transfer sebesar:</b> \
                                                <br/> \
                                                <span style='color: rgba(0, 0, 0, 0.87); font-family: &quot;Open Sans&quot;, Arial, sans-serif; margin: 0px; padding: 0px;'> \
                                                    <b style='font-weight:bold;margin: 0px; padding: 0px;'>"+currency.symbol+"."+value + " </b> \
                                                </span> \
                                            </h2> \
                                            <div style='font-size:13px;font-family:&quot;Lucida Grande&quot;, Helvetica, Verdana, Arial, sans-serif;color: rgb(51, 55, 58); font-family: &quot;Open Sans&quot;, Arial, sans-serif; font-size: 18px; margin: 0px; padding: 0px;'> \
                                                <span style='margin: 0px; padding: 0px;'>Ke:</span> \
                                                    <br/> \
                                                    <span> \
                                                        <b style='font-weight:bold;margin: 0px; padding: 0px;'> "+ donasis.bank_tujuan_id +" </b> \
                                                    </span> \
                                                    <br/> \
                                                    <span><b></b></span> \
                                                    <span><b>No Rek. "+ akad_donasi_rekening_id_text +" </b> a.n "+ bank_name.nama_rekening +"</span> \
                                                    <br/> \
                                                    <span> \
                                                        <b style='font-weight:bold;margin: 0px; padding: 0px;'>Atas Nama "+ donasis.nama_pemilik_rekening +" </b> \
                                                    </span> \
                                                    <br/> \
                                            </div>"


                    except ConnectionError as e:
                        raise Warning("Connection Fail")

            else:

                body_html +=    "<br/> \
                                <span>Mohon segera transfer sebelum:</span> \
                                <br/>\
                                <span><b style='font-weight:bold;margin: 0px; padding: 0px;'> "+ tanggal_akhir_bayar_sms +" </b></span> \
                                <br/> \
                                <blockquote style='border-style:none none none solid;padding:9px 18px 9px 18px;border-left-color:rgb(249, 249, 249);border-left-width:5px;font-size:16.25px;margin-bottom: 0px; margin-left: 40px; padding: 0px; border: 4px none rgb(246, 246, 246);'></blockquote> \
                                <b></b> \
                            </div> \
                            <h2 style='margin:18px 0 9px 0;font-size:20px;color:inherit;line-height:1.1;font-weight:bold;font-family: proxima-nova, HelveticaNeue-Light, &quot;Helvetica Neue Light&quot;, &quot;Helvetica Neue&quot;, Helvetica, Arial, &quot;Lucida Grande&quot;, sans-serif; line-height: 1.4; color: rgb(48, 55, 61); font-weight: 500; font-size: 30px; margin: 0px 0px 25px; padding: 0px;'> \
                                <b style='font-weight:bold;color: rgba(0, 0, 0, 0.87); font-family: &quot;Open Sans&quot;, Arial, sans-serif; margin: 0px; padding: 0px;'>Lakukan Transfer sebesar:</b> \
                                <br/> \
                                <span style='color: rgba(0, 0, 0, 0.87); font-family: &quot;Open Sans&quot;, Arial, sans-serif; margin: 0px; padding: 0px;'> \
                                    <b style='font-weight:bold;margin: 0px; padding: 0px;'>"+currency.symbol+"."+value + " </b> \
                                </span> \
                            </h2> \
                            <div style='font-size:13px;font-family:&quot;Lucida Grande&quot;, Helvetica, Verdana, Arial, sans-serif;color: rgb(51, 55, 58); font-family: &quot;Open Sans&quot;, Arial, sans-serif; font-size: 18px; margin: 0px; padding: 0px;'> \
                                <span style='margin: 0px; padding: 0px;'>Ke:</span> \
                                    <br/> \
                                    <span> \
                                        <b style='font-weight:bold;margin: 0px; padding: 0px;'> "+ donasis.bank_tujuan_id +" </b> \
                                    </span> \
                                    <br/> \
                                    <span><b></b></span> \
                                    <span><b>No Rek. "+ akad_donasi_rekening_id_text +" </b> a.n "+ bank_name.nama_rekening +"</span> \
                                    <br/> \
                                    <span> \
                                        <b style='font-weight:bold;margin: 0px; padding: 0px;'>Atas Nama "+ donasis.nama_pemilik_rekening +" </b> \
                                    </span> \
                                    <br/> \
                            </div>"
        else :

            midtrans = donasis.bank_tujuan_id.find("Midtrans")
            if midtrans > 0:
                try:
                    cek_midtrans = request.env['midtrans.token'].sudo().search([('default','=',True)],limit=1)
                except:
                    cek_midtrans = ""

                if cek_midtrans :
                
                    token = request.env['midtrans.token'].sudo().search([('default','=',True)],limit=1)
                    send_url = token.gateway
                    authorization = token.authorization
                    base_url = request.env['ir.config_parameter'].sudo().get_param('web.base.url').rstrip('/')
                    callback_url = str(base_url)+str(token.callback_url)

                    import_vals = {
                            "payment_type": "gopay",
                            "transaction_details": {
                                "gross_amount": nominal,
                                "order_id": no_transaksi
                            },
                            "gopay": {
                                    "enable_callback": True,
                                    "callback_url": callback_url
                            },
                            "customer_details": {
                                "first_name": nama,
                                "phone": telepon
                            },
                            "item_details": [
                            {
                               "id": "item01",
                               "price": nominal,
                               "quantity": 1,
                               "name": donasis.program_penyaluran_id.name
                            }
                           ]
                        }

                    payload = json.dumps(import_vals)

                    headers = {
                      'Accept': 'application/json',
                      'Content-Type': 'application/json',
                      'Authorization': authorization
                    }
                    # print("================================",payload)
                    try:
                        response = requests.post(send_url, headers=headers, data = payload)
                        res = response.json()

                        if res['status_code'] == '402':
                            raise Warning(_(res['status_message']))
                        else :
                            try:
                                img = res['actions'][0]['url']
                                redirect = res['actions'][1]['url']
                                # return response.text
                            except:
                                raise Warning(_(response.text))


                            body_html +=    "<br/> \
                                            <span>Mohon segera transfer sebelum:</span> \
                                            <br/>\
                                            <span><b style='font-weight:bold;margin: 0px; padding: 0px;'> "+ tanggal_akhir_bayar_sms +" </b></span> \
                                            <br/> \
                                            <blockquote style='border-style:none none none solid;padding:9px 18px 9px 18px;border-left-color:rgb(249, 249, 249);border-left-width:5px;font-size:16.25px;margin-bottom: 0px; margin-left: 40px; padding: 0px; border: 4px none rgb(246, 246, 246);'></blockquote> \
                                            <b></b> \
                                        </div> \
                                        <h2 style='margin:18px 0 9px 0;font-size:20px;color:inherit;line-height:1.1;font-weight:bold;font-family: proxima-nova, HelveticaNeue-Light, &quot;Helvetica Neue Light&quot;, &quot;Helvetica Neue&quot;, Helvetica, Arial, &quot;Lucida Grande&quot;, sans-serif; line-height: 1.4; color: rgb(48, 55, 61); font-weight: 500; font-size: 30px; margin: 0px 0px 25px; padding: 0px;'> \
                                            <b style='font-weight:bold;color: rgba(0, 0, 0, 0.87); font-family: &quot;Open Sans&quot;, Arial, sans-serif; margin: 0px; padding: 0px;'>Lakukan Transfer sebesar:</b> \
                                            <br/> \
                                            <span style='color: rgba(0, 0, 0, 0.87); font-family: &quot;Open Sans&quot;, Arial, sans-serif; margin: 0px; padding: 0px;'> \
                                                <b style='font-weight:bold;margin: 0px; padding: 0px;'>"+currency.symbol+"."+value + " </b> \
                                            </span> \
                                        </h2> \
                                        <div style='font-size:13px;font-family:&quot;Lucida Grande&quot;, Helvetica, Verdana, Arial, sans-serif;color: rgb(51, 55, 58); font-family: &quot;Open Sans&quot;, Arial, sans-serif; font-size: 18px; margin: 0px; padding: 0px;'> \
                                            <span style='margin: 0px; padding: 0px;'>Ke:</span> \
                                            <br/> \
                                            <span><b><img t-field="+img+" class='pull-left' style='width: 100%; padding-bottom:20px;'/></b></span> \
                                            <br/> \
                                        </div>\
                                        <div>\
                                            <span><b><a t-att-href="+redirect+"></b></span>\
                                        </div>"


                    except ConnectionError as e:
                        raise Warning("Connection Fail")


                else:
                    qr = str(bank_name.qr)
                    body_html +=    "<br/> \
                                    <span>Mohon segera transfer sebelum:</span> \
                                    <br/>\
                                    <span><b style='font-weight:bold;margin: 0px; padding: 0px;'> "+ tanggal_akhir_bayar_sms +" </b></span> \
                                    <br/> \
                                    <blockquote style='border-style:none none none solid;padding:9px 18px 9px 18px;border-left-color:rgb(249, 249, 249);border-left-width:5px;font-size:16.25px;margin-bottom: 0px; margin-left: 40px; padding: 0px; border: 4px none rgb(246, 246, 246);'></blockquote> \
                                    <b></b> \
                                </div> \
                                <h2 style='margin:18px 0 9px 0;font-size:20px;color:inherit;line-height:1.1;font-weight:bold;font-family: proxima-nova, HelveticaNeue-Light, &quot;Helvetica Neue Light&quot;, &quot;Helvetica Neue&quot;, Helvetica, Arial, &quot;Lucida Grande&quot;, sans-serif; line-height: 1.4; color: rgb(48, 55, 61); font-weight: 500; font-size: 30px; margin: 0px 0px 25px; padding: 0px;'> \
                                    <b style='font-weight:bold;color: rgba(0, 0, 0, 0.87); font-family: &quot;Open Sans&quot;, Arial, sans-serif; margin: 0px; padding: 0px;'>Lakukan Transfer sebesar:</b> \
                                    <br/> \
                                    <span style='color: rgba(0, 0, 0, 0.87); font-family: &quot;Open Sans&quot;, Arial, sans-serif; margin: 0px; padding: 0px;'> \
                                        <b style='font-weight:bold;margin: 0px; padding: 0px;'>"+currency.symbol+"."+value + " </b> \
                                    </span> \
                                </h2> \
                                <div style='font-size:13px;font-family:&quot;Lucida Grande&quot;, Helvetica, Verdana, Arial, sans-serif;color: rgb(51, 55, 58); font-family: &quot;Open Sans&quot;, Arial, sans-serif; font-size: 18px; margin: 0px; padding: 0px;'> \
                                    <span style='margin: 0px; padding: 0px;'>Ke:</span> \
                                        <br/> \
                                        <span> \
                                            <b style='font-weight:bold;margin: 0px; padding: 0px;'> "+ donasis.bank_tujuan_id +" </b> \
                                        </span> \
                                        <br/> \
                                        <span><b>QR Code</b></span> \
                                        <span><b>"+ qr +" </b></span> \
                                        <br/> \
                                        </div>"
                                        

            else:
                qr = str(bank_name.qr)
                body_html +=    "<br/> \
                                <span>Mohon segera transfer sebelum:</span> \
                                <br/>\
                                <span><b style='font-weight:bold;margin: 0px; padding: 0px;'> "+ tanggal_akhir_bayar_sms +" </b></span> \
                                <br/> \
                                <blockquote style='border-style:none none none solid;padding:9px 18px 9px 18px;border-left-color:rgb(249, 249, 249);border-left-width:5px;font-size:16.25px;margin-bottom: 0px; margin-left: 40px; padding: 0px; border: 4px none rgb(246, 246, 246);'></blockquote> \
                                <b></b> \
                            </div> \
                            <h2 style='margin:18px 0 9px 0;font-size:20px;color:inherit;line-height:1.1;font-weight:bold;font-family: proxima-nova, HelveticaNeue-Light, &quot;Helvetica Neue Light&quot;, &quot;Helvetica Neue&quot;, Helvetica, Arial, &quot;Lucida Grande&quot;, sans-serif; line-height: 1.4; color: rgb(48, 55, 61); font-weight: 500; font-size: 30px; margin: 0px 0px 25px; padding: 0px;'> \
                                <b style='font-weight:bold;color: rgba(0, 0, 0, 0.87); font-family: &quot;Open Sans&quot;, Arial, sans-serif; margin: 0px; padding: 0px;'>Lakukan Transfer sebesar:</b> \
                                <br/> \
                                <span style='color: rgba(0, 0, 0, 0.87); font-family: &quot;Open Sans&quot;, Arial, sans-serif; margin: 0px; padding: 0px;'> \
                                    <b style='font-weight:bold;margin: 0px; padding: 0px;'>"+currency.symbol+"."+value + " </b> \
                                </span> \
                            </h2> \
                            <div style='font-size:13px;font-family:&quot;Lucida Grande&quot;, Helvetica, Verdana, Arial, sans-serif;color: rgb(51, 55, 58); font-family: &quot;Open Sans&quot;, Arial, sans-serif; font-size: 18px; margin: 0px; padding: 0px;'> \
                                <span style='margin: 0px; padding: 0px;'>Ke:</span> \
                                    <br/> \
                                    <span> \
                                        <b style='font-weight:bold;margin: 0px; padding: 0px;'> "+ donasis.bank_tujuan_id +" </b> \
                                    </span> \
                                    <br/> \
                                    <span><b>QR Code</b></span> \
                                    <span><b>"+ qr +" </b></span> \
                                    <br/> \
                                    </div>"

        if mailing.body_html :
            body_html = body_html + mailing.body_html + body_pembayaran
        else :
            body_html = body_html + body_pembayaran

        email_bcc = campaign_email
        if mailing.email_bcc :
                email_bcc = email_bcc+','+mailing.email_bcc

        for test_mail in test_emails:
            mail_values = {
                'email_from': mailing.email_from,
                'email_to': test_mail,
                'email_cc': mailing.email_cc,
                'email_bcc': email_bcc,
                'subject': mailing.name,
                'body_html': body_html,
                'auto_delete': True,
            }

            mail = request.env['mail.mail'].create(mail_values)
            mails |= mail

        mails.send()

        donasi_vals = {
            'state' : 'confirm',
            'tanggal_akhir_bayar' : jam_end,
            }

        donasis_write = donasis.write(donasi_vals)

        bank_code = donasis.bank_tujuan_id[-4:-1];
        bank_metodas = request.env['bank.metoda'].sudo().search([('bank_id.bic','=',bank_code)])

        if donasis.akad_donasi_id.id == 4:
            nama_pemilik_rekening = 'Matahatimu - ' + donasis.nama
        else:
            nama_pemilik_rekening = 'zisindosat - ' + donasis.nama

        donasi_rcv_vals = {
            'no_transaksi' : donasis.no_transaksi,
            'donatur_id': donasis.donatur_id.id,
            'akad_donasi_id': donasis.akad_donasi_id.id,
            'zakat_id': donasis.zakat_id.id,
            'metoda_pembayaran_id' : donasis.metoda_pembayaran_id.id,
            'nama' : donasis.nama,
            'atas_nama' : donasis.atas_nama,
            'bank_tujuan_id' : donasis.bank_tujuan_id,
            'nama_pemilik_rekening' : nama_pemilik_rekening,
            'akad_donasi_rekening_id' : donasis.akad_donasi_rekening_id,
            'mata_uang' : donasis.mata_uang.id,
            'nominal': donasis.nominal,
            'rate': donasis.rate,
            'idr_nominal': donasis.idr_nominal,
            'lokasi_jemput_zakat' : donasis.lokasi_jemput_zakat,
            'is_distribusi_manual' : donasis.is_distribusi_manual,
            'alokasi_donasi_id' :   donasis.alokasi_donasi_id.id,
            'program_penyaluran_id': donasis.program_penyaluran_id.id,
            'validity' : donasis.validity,
            'source': donasis.source,
            'state' : 'confirm',
            'tanggal_akhir_bayar' : donasis.tanggal_akhir_bayar,
            'jns_qurban': donasis.jns_qurban.id,
            'product_qurban': donasis.product_qurban.id,
            'jml_qurban': donasis.jml_qurban,
            'btk_qurban': donasis.btk_qurban.id,
        }
        donasisrcv = request.env['donasi.receivable.virtual.account'].sudo().create(donasi_rcv_vals)

        if program.quota_id:
            if quota:
                if nominal_min:
                    value_quota = quota.quantity_donasi + divmod(donasis.idr_nominal, nominal_min)[0]
                else:
                    value_quota = quota.quantity_donasi + 1
                quota_val = {'quantity_donasi': value_quota}
                quota.write(quota_val)

        return request.render('ekoziska.donasi_sukses', {'donasis':donasisrcv, 'bank_metodas': bank_metodas, 'jam': j.jam ,'akad_donasi_rekening_id_text':akad_donasi_rekening_id_text ,'qr':bank_name.qr ,'currency':currency.symbol ,'nama_rekening':bank_name.nama_rekening, 'img':img, 'redirect' : redirect, 'pembayaran': pembayaran.name})


    @http.route('/donasi_batal/', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def donasi_batal(self, donasis, donasis_id, **post):
        j = request.env['jam.class']
        curr_user = request.env.user;
        
        donasi_vals = {
            'state' : 'cancel',
        }
        donasis = request.env['donasi'].sudo().search([('id','=',donasis_id)])
        donasis = donasis.write(donasi_vals)
        donasis = request.env['donasi'].sudo().search([('id','=',donasis_id)])
        return request.render('ekoziska.donasi_batal', {'donasis':donasis, 'jam': j.jam})

    @http.route('/donasi_selesai/', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def donasi_selesai(self, donasis, donasis_id, **post):
        j = request.env['jam.class']
        curr_user = request.env.user;
        
        return http.local_redirect('/' )


    @http.route('/test_notificationx', type='http', auth='public', methods=['GET'], csrf=False, website=True, content = 'noindex' , sitemap=False)
    def test_notificationx(self, **get):
        token = 'APA91bEWDU8II1ESnhNPiWO2bKFOvnhHDut8FU87AwqcvFSgMwFfVAYFwNP2ZuouhM3mKxAEpbf12j1Q1S35hOqpRJkM1Gp0FUiACWGsd6wTe8SM_4hvpZiehvZhvVkwiwSTF0R7MsMm'
        title = 'Transfer Diterima'
        message = "Alhamdulillah. Anda baru saja mengirim Rp.XXX.XXX ke Program XXXX"
        user_id = "456"
        time = "01-01-2019 01:01:01"
        post_data = {"to": 'fjW4j99cmfM:' + token,
                     "data": {"title": title,
                              "message": message,
                              "program_id": "123",
                              "user_id": user_id,
                              "time": time}
                     }

        header_data = {
            'Authorization': 'key=AAAArjwnJTg:APA91bHu3NpFqmWXsBlpEZF9pey5PEyV73J0WhImTLUmiT6u1yMtL2xt7bb0hD_pYHIHPkXLoFK2HoDuUQ60xIuJzrujbNYO8uK7AVmV6YUeCwWJc91T2qA85MY0yYgPAUpNr0sHGgVI',
            # 'Authorization': 'key=AAAAFWELB6o:APA91bGqRQ4IHqy8855iXtRMr2SjWpFGpxORg87D-E49P2uMLDkRwLVpetRQsTTqa4S9bRCPyEpDpIQtNbl3KFR3YUiu7LAnvOzdkxVUqjobYF470fKKsuwUwywut0UGeM8uLB1NjSmv',
            'Content-Type': 'application/json'}

        r = requests.post('https://fcm.googleapis.com/fcm/send',
                          data=json.dumps(post_data),
                          headers=header_data)

        # print('\n\nStatus: %d'.format(r.status_code))
        # print('TOTAL_TIME: %f'.format(r.elapsed.total_seconds()))
        print(r.text)

        return "done"
