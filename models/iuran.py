try:
    import qrcode
except ImportError:
    qrcode = None
try:
    import base64
except ImportError:
    base64 = None
from io import BytesIO

from odoo import tools, models, api, fields, _
from datetime import datetime
from pytz import timezone
import time
from odoo.exceptions import Warning, UserError


class Member_Function (models.Model):
    _name='member.function'
    _description='zis member function'
    _rec_name = 'name'
    
    name = fields.Char(string="Function")
    value_iuran = fields.Integer(string="Iuran Wajib")
    active = fields.Boolean(string="Active")

class Member_Type (models.Model):
    _name='member.type'
    _description='zis member type'
    _rec_name = 'name'
    
    name = fields.Char(string="Type")
    value_infaq = fields.Integer(string="Infaq")
    active = fields.Boolean(string="Active")

class Member_Pangkal (models.Model):
    _name='member.pangkal'
    _description='zis member uang pangkal'
    _rec_name = 'name'
    
    name = fields.Char(string="Name")
    value_pangkal = fields.Integer(string="Iuran Uang Pangkal")
    pam = fields.Many2one('program.penyaluran',string="Pendaftaran Anggota Muhammadiyah", domain=[('akad_donasi_id.name','ilike','iuran')])
    iwa = fields.Many2one('program.penyaluran',string="Iuran Wajib Anggota", domain=[('akad_donasi_id.name','ilike','iuran')])
    ifa = fields.Many2one('program.penyaluran',string="Iuran Infaq Anggota", domain=[('akad_donasi_id.name','ilike','iuran')])
    active = fields.Boolean(string="Active")


class Member_Register (models.Model):
    _name='member.register'
    _description='zis member register'
    _rec_name = 'kam'

    # @api.multi
    @api.depends('name', 'kam')
    def name_get(self):
        result = []
        for move in self:
            name = str(move.kam)+'  '+ str(move.name)
            result.append((move.id, name))
        return result
    
    foto = fields.Binary(string="Foto")
    name = fields.Char(string="Name")
    email = fields.Char(string="Email")
    telepon = fields.Char(string="telepon")
    jenis_kelamin = fields.Selection([('pria','Pria'),('wanita','Wanita')], string="Jenis kelamin")
    function = fields.Many2one('member.function',string="Posisi")
    tipe = fields.Many2one('member.type',string="Tipe")
    uang_pangkal = fields.Boolean(string="Uang Pangkal")
    kam = fields.Char(string="KAM")
    wilayah = fields.Many2one("wilayah", string="Wilayah", domain=[('active','=','1')])
    daerah = fields.Many2one("daerah", string="Daerah", domain=[('active','=','1')])
    cabang = fields.Char(string="Cabang")
    rating = fields.Char(string="Rating")
    active = fields.Boolean(string="Active", default="True")
    qr = fields.Binary(string="QR Code" , compute="_comp_qr")

    _sql_constraints = [
        # ('code_kam_uniq', 'unique (kam)', 'Kode Kartu Anggota Muhammadyah harus unique !'),
        # ('code_kam_uniq', 'unique (kam,telepon)', 'Kode Kartu Anggota & telepon harus unique !'),
        ('code_tel_uniq', 'unique (telepon)', 'Telpon Anggota Muhammadyah harus unique !'),
    ]


    def _comp_qr(self):
        if qrcode and base64:
            for rec in self :
                if not rec.kam:
                    raise UserError(_('Set Kartu Anggota Muhammadyah'))
                qr = qrcode.QRCode(
                    version=1,
                    error_correction=qrcode.constants.ERROR_CORRECT_L,
                    box_size=10,
                    border=4,
                )
                qr.add_data(rec.kam)
                qr.make(fit=True)

                img = qr.make_image()
                temp = BytesIO()
                img.save(temp, format="PNG")
                qr_image = base64.b64encode(temp.getvalue())
                self.qr = qr_image
        else:
            raise UserError(_('Necessary Requirements To Run This Operation Is Not Satisfied'))

    @api.depends('kam')
    def generate_qr(self):
        if qrcode and base64:
            if not self.kam:
                raise UserError(_('Set Kartu Anggota Muhammadyah'))
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=10,
                border=4,
            )
            qr.add_data(self.kam)
            qr.make(fit=True)

            img = qr.make_image()
            temp = BytesIO()
            img.save(temp, format="PNG")
            qr_image = base64.b64encode(temp.getvalue())
            self.write({'qr': qr_image})
            # return self.env.ref('customer_product_qrcode.print_qr').report_action(self, data={'data': self.id, 'type': 'cust'})
        else:
            raise UserError(_('Necessary Requirements To Run This Operation Is Not Satisfied'))

    # # @api.multi
    # def get_partner_by_qr(self, **args):
    #     return self.env['res.partner'].search([('sequence', '=', self.id), ], limit=1).id

class Iuran_Koletif_Parent (models.Model):
    _name='iuran.kolektif'
    _description='zis iuran kolektip parent'
    _rec_name = 'no_transaksi'
    _order = 'tanggal desc'

    no_transaksi = fields.Char(string="No Transaksi", required=True, index=True, copy=False, default='New')
    member_id = fields.Many2one ('member.register',string='Anggota Muhammadiyah')
    tanggal = fields.Datetime('Tanggal', default=lambda self:fields.Datetime.now())
    donatur_id = fields.Many2one ('res.partner', string='Donatur', required=True)
    telepon = fields.Char(string="telepon")
    akad_donasi_id = fields.Many2one ('akad.donasi', string='Akad Donasi',default=5)
    mata_uang = fields.Many2one ('res.currency', string='Mata Uang')
    nominal = fields.Float(string="Nominal",compute='_compute_nominal',)
    akad_donasi_rekening_id  = fields.Char(string='Rekening')
    metoda_pembayaran_id  = fields.Many2one ('metoda.pembayaran', string='Metoda Pembayaran', domain="[('penerima_bank', '=', '1')]")
    bank_tujuan_id  = fields.Many2one('res.bank',string='Bank', domain="[('metoda_id', '=', metoda_pembayaran_id)]")
    tanggal_bayar = fields.Datetime('Tanggal Bayar')
    state = fields.Selection([('draft','Draft'), ('cancel','Cancel'), ('confirm','Confirm'), ('done','Done')], string="Status", default='draft')
    kolektif_ids = fields.One2many ('iuran', 'kolektif_id', string='Anggota' , ondelete='cascade')


    @api.onchange ('donatur_id','bank_tujuan_id','metoda_pembayaran_id')
    def _donatur_id(self):
        metoda_id = self.metoda_pembayaran_id.id
        va_account = self.donatur_id.no_virtual_account
        bic_va = self.bank_tujuan_id.bic_va
        akad_donasi_rekening_id = ''
        if bic_va and va_account :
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


class Iuran (models.Model):
    _name='iuran'
    _description='zis iuran'
    _rec_name = 'kam'

    @api.onchange ('kam','jml_bulan','nominal')
    def _compute_nominal(self):
        for record in self:
            nom_jab = self.kam.function.value_iuran;
            nom_tipe = self.kam.tipe.value_infaq;
            # record.iuran = float(nom_jab);
            record.iwa = float(nom_jab);
            record.ifa = float(nom_tipe);
            jml_bulan = self.jml_bulan;
            record.nominal = float(nom_jab)*int(jml_bulan) + float(nom_tipe)*int(jml_bulan);

        # if self.transaksi == 'Iuran Wajib Anggota' :
        #     for record in self:
        #         nom_jab = self.kam.function.value_iuran;
        #         record.iuran = float(nom_jab);
        #         jml_bulan = self.jml_bulan;
        #         record.nominal = float(nom_jab)*int(jml_bulan);

        # if self.transaksi == 'Iuran Infaq Anggota' :
        #     for record in self:
        #         nom_tipe = self.kam.tipe.value_infaq;
        #         record.iuran = float(nom_tipe);
        #         jml_bulan = self.jml_bulan;
        #         record.nominal = float(nom_tipe)*int(jml_bulan);

 
    kolektif_id = fields.Many2one ('iuran.kolektif', string='Anggota')
    # transaksi = fields.Selection([('Iuran Wajib Anggota','Iuran Wajib Anggota'), ('Iuran Infaq Anggota','Iuran Infaq Anggota')], string="Transaksi")
    tanggal = fields.Datetime('Tanggal', default=lambda self:fields.Datetime.now())
    kam = fields.Many2one ('member.register',string='Kartu Anggota Muhammadiyah')
    awal_periode_id = fields.Many2one ('iuran.period',string='Perioda')
    # awal_periode_bayar = fields.Char('Awal Periode Bayar')
    jml_bulan = fields.Selection([('1','Bulanan'), ('3','Triwulan'), ('6','Semesteran'), ('12','Tahunan')], string="Pembayaran" , default='1')
    pam = fields.Float(string="Pendaftaran Anggota Muhammadiyah")
    iwa = fields.Float(string="Iuran Wajib Anggota")
    ifa = fields.Float(string="Iuran Infaq Anggota")
    # iuran = fields.Float(string="Iuran")
    nominal = fields.Float(string="Nominal")


class Iuran_temp (models.Model):
    _name='iuran.temp'
    _description='zis iuran temp'
    _rec_name = 'kam'

    @api.onchange ('kam','jml_bulan','nominal')
    def _compute_nominal(self):
        for record in self:
            nom_jab = self.kam.function.value_iuran;
            nom_tipe = self.kam.tipe.value_infaq;
            record.iwa = float(nom_jab);
            record.ifa = float(nom_jab);
            # record.iuran = float(nom_jab);
            jml_bulan = self.jml_bulan;
            record.nominal = float(nom_jab)*int(jml_bulan) + float(nom_tipe)*int(jml_bulan);

        # if self.transaksi == 'Iuran Wajib Anggota' :
        #     for record in self:
        #         nom_jab = self.kam.function.value_iuran;
        #         record.iuran = float(nom_jab);
        #         jml_bulan = self.jml_bulan;
        #         record.nominal = float(nom_jab)*int(jml_bulan);

        # if self.transaksi == 'Iuran Infaq Anggota' :
        #     for record in self:
        #         nom_tipe = self.kam.tipe.value_infaq;
        #         record.iuran = float(nom_tipe);
        #         jml_bulan = self.jml_bulan;
        #         record.nominal = float(nom_tipe)*int(jml_bulan);

 
    kolektif_id = fields.Many2one ('iuran.kolektif', string='Anggota')
    transaksi = fields.Selection([('Iuran Wajib Anggota','Iuran Wajib Anggota'), ('Iuran Infaq Anggota','Iuran Infaq Anggota')], string="Transaksi")
    tanggal = fields.Datetime('Tanggal', default=lambda self:fields.Datetime.now())
    kam = fields.Many2one ('member.register',string='Kartu Anggota Muhammadiyah')
    awal_periode_id = fields.Many2one ('iuran.period',string='Perioda')
    # awal_periode_bayar = fields.Char('Awal Periode Bayar')
    jml_bulan = fields.Selection([('1','Bulanan'), ('3','Triwulan'), ('6','Semesteran'), ('12','Tahunan')], string="Pembayaran" , default='1')
    pam = fields.Float(string="Pendaftaran Anggota Muhammadiyah")
    iwa = fields.Float(string="Iuran Wajib Anggota")
    ifa = fields.Float(string="Iuran Infaq Anggota")
    iuran = fields.Float(string="Iuran")
    nominal = fields.Float(string="Nominal")
    telepon = fields.Char(string="telepon")


class wilayah (models.Model):
    _name='wilayah'
    _description='zis wilayah'
    _rec_name = 'name'
    
    kode = fields.Char(string="Kode")
    name = fields.Char(string="wilayah")
    active = fields.Boolean(string="Active", default="True")

class daerah (models.Model):
    _name='daerah'
    _description='zis daerah'
    _rec_name = 'name'
    
    wilayah = fields.Many2one('wilayah',string="Wilayah")
    kode = fields.Char(string="Kode")
    name = fields.Char(string="Daerah")
    active = fields.Boolean(string="Active", default="True")

class Period_Iuran(models.Model):
    _name = 'iuran.period'
    _description = 'Perioda Iuran'
    _order = 'periodId'
    _sql_constraints = [
        ('PeriodKey', 'unique(name)', 'Period must be unique!'),
    ]
    periodId = fields.Char(string="Period Id", required=True, index=True)
    name = fields.Char(string="Period", required=True)