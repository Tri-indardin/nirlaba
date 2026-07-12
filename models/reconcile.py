from odoo import tools, models, api, fields, _
from datetime import datetime
from pytz import timezone
import time
from odoo.exceptions import Warning, UserError
import requests
from dateutil.parser import parse

class Donasi_Reconcile (models.Model):
    _name='donasi.reconcile'
    _description='Donasi Reconcile'
    _rec_name = 'number'
    
    
    number = fields.Char(string="No")
    waktu_transaksi = fields.Char(string="Waktu Transaksi")
    referensi = fields.Char(string="No. Referensi")
    nama_pengirim = fields.Char(string="Nama Pengirim")
    bank_pengirim = fields.Char(string="Bank Pengirim")
    nama_penerima = fields.Char(string="Nama Penerima")
    bank_penerima = fields.Char(string="Bank Penerima")
    deskripsi = fields.Char(string="Deskripsi")
    debet = fields.Float(string="Debet")
    kredit = fields.Float(string="Kredit")
    saldo_riil = fields.Float(string="Saldo Riil")
    kode = fields.Char(string="Kode")
    state = fields.Selection([('draft','Draft'),('verified','Verified')], string="Status", default='draft')

    @api.model
    def create(self, vals):
        referensi = vals['referensi']
        no_transaksi = self.env['donasi'].sudo().search([('no_transaksi','=',referensi)], limit=1).id

        if not no_transaksi :
            waktu_transaksi = vals['waktu_transaksi']
            try:
                tgl = datetime.strptime(waktu_transaksi, "%d/%m/%y %H:%M") 
            except :
                try:
                    tgl = datetime.strptime(waktu_transaksi, "%d/%m/%Y %H:%M") 
                except :
                    try:
                        tgl = datetime.strptime(waktu_transaksi, "%d-%m-%y %H:%M") 
                    except Exception:
                        tgl = datetime.strptime(waktu_transaksi, "%d-%m-%Y %H:%M") 

            bank_penerima = vals['bank_penerima']
            if  vals['nama_pengirim'] : 
                nama = vals['nama_pengirim']
            else :
                nama = 'No Name'

            donatur_id = self.env['res.partner'].sudo().search([('name','=',nama)], limit=1).id

            if not donatur_id :
                no_virtual_account = self.env['ir.sequence'].sudo().next_by_code('ekoziska.va.seq') or ' '
                act = self.env['ir.actions.actions'].sudo().search([('name','=','Website Homepage')], limit=1).id
                
                query = ("""INSERT INTO res_partner (name,display_name,email,mobile,phone,is_donatur,active,customer_rank,no_virtual_account) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)""")
                params = (nama,nama,nama,nama,nama,True,True,1,no_virtual_account)
                # self.env.cr.execute("""INSERT INTO res_partner (name,email,mobile,phone,is_donatur,active,customer_rank,no_virtual_account) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)""",(nama,True,True,1,))
                self.env.cr.execute(query,params)


                donatur_id = self.env['res.partner'].sudo().search([('name','=',nama)], limit=1).id

                user_vals = {
                    'name': nama,
                    'login': nama,
                    'password': 'P4ssw0rd',
                    'phone': nama,
                    'partner_id': donatur_id,
                    'email': nama,
                    'share': True,
                    'active': True,
                    'employee': False,
                    'tz': 'Asia/Jakarta',
                    'action_id': act,
                    'sale_team_id' : '',
                }
                users = self.env['res.users'].sudo().create(user_vals)


            akad_donasi_id = self.env['akad.donasi'].sudo().search([('name','=','Infaq/Sodaqoh')], limit=1).id
            mata_uang_id = self.env['res.currency'].sudo().search([('name','ilike','IDR')], limit=1).id
            rekening = self.env['res.bank'].sudo().search([('name','ilike',bank_penerima),('akad_donasi_id','=',akad_donasi_id)], limit=1).rekening

            donasi_vals = { 

                'nama'                        : nama,  
                'donatur_id'                  : donatur_id,  
                'tanggal'                     : tgl,
                'no_transaksi'                : vals['referensi'],
                'akad_donasi_id'              : akad_donasi_id,
                'nominal'                     : vals['kredit'],
                'idr_nominal'                 : vals['kredit'],
                'mata_uang'                   : mata_uang_id,
                'bank_tujuan_id'              : bank_penerima,
                'nama_pemilik_rekening'       : vals['nama_penerima'],
                'tanggal_bayar'               : tgl,
                'akad_donasi_rekening_id'     : rekening,
                # 'program_penyaluran_id'       : program_penyaluran_id,
                'state'                       : 'paid'

            }
            self.env['donasi'].reconcile_donasi(donasi_vals)
      

            

            kredit = float(vals['kredit']) 
            donasis = self.env['donasi'].search([('nominal', '=', kredit)])
            for don in donasis :
                mobile_no = don.telepon_donatur
                nominal = don.nominal

                self.env['gateway_setup_giftdata'].send_giftdata_link(mobile_no,nominal)


            rev_donasis = self.env['donasi.receivable.virtual.account'].sudo().search([('nominal', '=', kredit)])
            for don_rev in rev_donasis :
                don_rev.send_reconcile_mail()
                don_rev.unlink();

            vals.update({'state' : 'verified'})
            return super(Donasi_Reconcile, self).create(vals)

        else:
            vals.update({'state' : 'draft'})
            return super(Donasi_Reconcile, self).create(vals)


