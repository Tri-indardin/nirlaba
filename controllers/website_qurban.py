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
    @http.route('/tabungan_qurban', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def tabungan_qurban_view(self, **post):
        j = request.env['jam.class']
        curr_user = request.env.user;

        banks = request.env['res.bank'].sudo().search([('active','=','1'),('active_va','=','1')])
        currencies = request.env['res.currency'].sudo().search([('active','=','1'),('name','ilike','IDR')])
        metoda_pembayarans = request.env['metoda.pembayaran'].sudo().search([('active','=',True),('name','ilike','Virtual Account')])
        akad_donasis = request.env['akad.donasi'].sudo().search([('active','=','1'),('name','ilike','Tabungan Qurban')])

        values = {
            'curr_user': curr_user, 
            'jam': j.jam, 
            'banks': banks,
            'currencies': currencies,
            'metoda_pembayarans': metoda_pembayarans,
            'akad_donasis': akad_donasis,
            }

 
        return request.render('ekoziska.tabungan_qurban_page', values)



    @http.route('/pembayaran_tabungan_qurban', type='http', auth='public', methods=['POST'], csrf=False, website=True, content = 'noindex' , sitemap=False)
    def pembayaran_tabungan_qurban(self, **post):
        
        j = request.env['jam.class']

        nama = post.get('nama')
        email = post.get('email')
        nominal = post.get('nominal')

        cek_user = request.env['res.partner'].sudo().search([('email','=',email)], limit=1)
        if not cek_user :
            no_virtual_account = request.env['ir.sequence'].sudo().next_by_code('ekoziska.va.seq') or ' '
            donatur_vals = {
                'name': nama,
                'email': email,
                # 'mobile': telepon,
                # 'phone': telepon,
                'customer': True,
                'no_virtual_account': no_virtual_account,
            }
            donatur = request.env['res.partner'].sudo().create(donatur_vals)
            user_vals = {
                    'name': nama,
                    'login': email,
                    'password': 'P4ssw0rd',
                    # 'phone': telepon,
                    'partner_id': donatur[0].id,
                    'email': email,
                    'share': True,
                    'active': True,
                    'employee': False,
                    'tz': 'Asia/Jakarta',
                    'sale_team_id' : '',
                }
            users = request.env['res.users'].sudo().create(user_vals)

        curr_users = request.env['res.partner'].sudo().search([('email','=',email)], limit=1)
        for partner_id in curr_users :
            telepon = partner_id.phone
            va_account = partner_id.no_virtual_account
            donatur_id = partner_id.id



        mata_uang = post.get('mata_uang')
        currencies = request.env['res.currency'].sudo().search([('id','=',mata_uang)])
        currencies_name = currencies.name
        metoda_pembayaran = post.get('metoda_pembayaran')
        validity = post.get('validity')
        akad_donasi_id = post.get('ad')
        bank_tujuan = post.get('bank_tujuan')
        banks = request.env['res.bank'].sudo().search([('name','ilike',bank_tujuan)])
        bic_va = banks.bic_va
        banks_id = banks.id
        bank_tujuan_name = banks.name +' ('+ banks.bic +')';

        akad_donasi_rekening_id = str(bic_va) + str(va_account)
        no_transaksi = request.env['ir.sequence'].sudo().next_by_code('ekoziska.donasi.seq') or ' '
        if nominal :
            iuran_vals = {
                    'no_transaksi' : no_transaksi,
                    'donatur_id': donatur_id,
                    'akad_donasi_id': akad_donasi_id,
                    'metoda_pembayaran_id' : metoda_pembayaran,
                    'nama' : nama,
                    'bank_tujuan_id' : bank_tujuan_name,
                    'mata_uang' : mata_uang,
                    'nominal': nominal,
                    'source': 'zisindosat',
                    'validity' : validity,
                    'telepon_donatur': telepon,
                    'akad_donasi_rekening_id' : akad_donasi_rekening_id,
                    'state' : 'confirm',
                }
            donasis = request.env['donasi'].sudo().create(iuran_vals)
            donasisrcv = request.env['donasi.receivable.virtual.account'].sudo().create(iuran_vals)
        
        
        qurban_values = {
                    'no_transaksi' : no_transaksi,
                    'donatur_id': donatur_id,
                    'akad_donasi_id': akad_donasi_id,
                    'metoda_pembayaran_id' : metoda_pembayaran,
                    'bank_tujuan_id' : banks_id,
                    'mata_uang' : mata_uang,
                    'akad_donasi_rekening_id' : akad_donasi_rekening_id,
                    'state' : 'confirm',
                }
        qurbans = request.env['tabungan.qurban'].sudo().create(qurban_values)


        norek = str(donasis.akad_donasi_rekening_id)    
        akad_donasi_rekening_id_text = norek[0:4] + "." + norek[4:8] + "." + norek[8:12] + "." + norek[12:16];
        values = {
                'donasis':donasis, 
                'akad_donasi_rekening_id_text':akad_donasi_rekening_id_text,
                'jam': j.jam
            }

        return request.render('ekoziska.tabungan_qurban_konfirmasi', values)

