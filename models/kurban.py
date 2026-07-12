from odoo import models, api, fields
from odoo.osv import osv
from datetime import datetime
from pytz import timezone
import time

class Kurban (models.Model):
    _name='ekoziska.kurban'
    _description='kurban'
    _rec_name = 'name'
    
    name = fields.Many2one('ekoziska.jenis.kurban' , string="Jenis Qurban")
    akad_donasi_id = fields.Many2one ('akad.donasi', string='Akad Donasi', store=True)
    wilayah_id = fields.Many2one('area.penyaluran' ,string="Wilayah")
    kab_id = fields.Many2one('area.penyaluran.line', string="Kab/Kota", domain="[('penyaluran_id','=',wilayah_id)]")
    remark = fields.Char(String="Keterangan")
    active = fields.Boolean(string="active", default=True)
    product_hewan_ids = fields.Many2many ('product.template', 'product_hewan_id', string='Qurban', copy=True,  domain="[('categ_id.name', '=', 'Qurban')]")
    wilayah_qurban_id = fields.Many2one('program.penyaluran' ,string="Wilayah Qurban")

class product_template_qurban (models.Model):
    _inherit='product.template'

    bentuk_qurban = fields.Many2one('ekoziska.bentuk.kurban' ,string="Bentuk Qurban")
    country_id = fields.Many2one('res.country' ,string="Country")


class Jenis_Kurban (models.Model):
    _name='ekoziska.jenis.kurban'
    _description='jenis kurban'
    _rec_name = 'name'
    
    name = fields.Char(String="Name")

class Bentuk_Kurban (models.Model):
    _name='ekoziska.bentuk.kurban'
    _description='bentuk kurban'
    _rec_name = 'name'
    
    name = fields.Char(String="Name")
    bentuk_ids = fields.One2many('ekoziska.bentuk.kurbanline', 'bentuk_id' ,string="Bentuk Qurban")

class Bentuk_Kurban_line (models.Model):
    _name='ekoziska.bentuk.kurbanline'
    _description='bentuk kurban line'
    _rec_name = 'country_id'


    bentuk_id = fields.Many2one('ekoziska.bentuk.kurban' ,string="Bentuk Qurban")
    country_id = fields.Many2one('res.country' ,string="Country")


class Tabungan_qurban (models.Model):
    _name='tabungan.qurban'
    _description='ekoziska qurban tabungan'
    _rec_name = 'no_transaksi'
    _order = 'tanggal desc'

    no_transaksi = fields.Char(string="No Transaksi", required=True, index=True, copy=False, default='New')
    tanggal = fields.Datetime('Tanggal', default=lambda self:fields.Datetime.now())
    donatur_id = fields.Many2one ('res.partner', string='Donatur', required=True)
    akad_donasi_id = fields.Many2one ('akad.donasi', string='Akad Donasi',default=5)
    mata_uang = fields.Many2one ('res.currency', string='Mata Uang', required=True)
    nominal = fields.Float(string="Nominal",compute='_compute_nominal',)
    bank_tujuan_id  = fields.Many2one('res.bank',string='Bank', required=True)
    akad_donasi_rekening_id  = fields.Char(string='Rekening')
    metoda_pembayaran_id  = fields.Many2one ('metoda.pembayaran', string='Metoda Pembayaran', required=True)
    tanggal_bayar = fields.Datetime('Tanggal Bayar')
    state = fields.Selection([('draft','Draft'), ('cancel','Cancel'), ('confirm','Confirm'), ('done','Done')], string="Status", default='draft')
    kolektif_ids = fields.One2many ('iuran', 'kolektif_id', string='Anggota' , ondelete='cascade')


    @api.onchange ('donatur_id','bank_tujuan_id')
    def _donatur_id(self):
        va_account = self.donatur_id.no_virtual_account
        bic_va = self.bank_tujuan_id.bic_va
        akad_donasi_rekening_id = str(bic_va) + str(va_account)
        self.akad_donasi_rekening_id = akad_donasi_rekening_id

        metoda_pembayaran = self.env['metoda.pembayaran'].sudo().search([('active','=','1'),('name','ilike','Virtual Account')])
        for metoda in metoda_pembayaran :
            self.metoda_pembayaran_id = metoda.id





    def _compute_nominal(self):
        
        for record in self :
            nominal = 0;
            for rec in record.kolektif_ids :
                nominal = float(nominal) + float(rec.nominal);

            record.nominal = nominal

    # @api.multi
    def action_set_to_draft(self):
        return self.write({'state': 'draft'})

    # @api.multi
    def action_confirm(self, vals):
        if vals.get('no_transaksi', 'New') == 'New':
            no_transaksi = self.env['ir.sequence'].next_by_code('ekoziska.donasi.seq') or '/'

        donatur_id = self.donatur_id.id
        akad_donasis = self.env['akad.donasi'].sudo().search([('active','=','1'),('name','ilike','Iuran')])
        metoda_pembayaran = self.metoda_pembayaran_id.id
        nama = self.donatur_id.name
        bank_tujuan_id = self.bank_tujuan_id.id
        mata_uang = self.mata_uang.id
        nominal = self.nominal
        validity = self.metoda_pembayaran_id.id
        akad_donasi_rekening_id = self.akad_donasi_rekening_id

        iuran_vals = {
                    'no_transaksi' : no_transaksi,
                    'donatur_id': donatur_id,
                    'akad_donasi_id': akad_donasis.id,
                    'metoda_pembayaran_id' : metoda_pembayaran,
                    'nama' : nama,
                    'bank_tujuan_id' : bank_tujuan_id,
                    'mata_uang' : mata_uang,
                    'nominal': nominal,
                    'source': 'zisindosat',
                    'validity' : validity,
                    'akad_donasi_rekening_id' : akad_donasi_rekening_id,
                    'state' : 'confirm',
                }
                
        donasis = self.env['donasi'].sudo().create(iuran_vals)
        donasisrcv = self.env['donasi.receivable.virtual.account'].sudo().create(iuran_vals)

        return self.write({'state': 'confirm','no_transaksi': no_transaksi})

    # @api.multi
    def action_done(self):
        return self.write({'state': 'done'})

    # @api.multi
    def action_cancel(self):
        return self.write({'state': 'cancel'})
