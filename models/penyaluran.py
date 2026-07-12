from odoo import models, api, fields
from odoo.osv import osv
from datetime import datetime
from pytz import timezone
import time
from odoo.addons.http_routing.models.ir_http import slugify, unslug

class Pilar (models.Model):
    _name        = 'ekoziska.pilar'
    _description = 'Pilar Program Penyaluran'
    _rec_name = 'name'
    
    name = fields.Char(string="Pilar")
    info = fields.Text(string="Info Potongan")
    active = fields.Boolean(string="Active", default=True)
    image = fields.Binary(string="Image")
    program_sum_zisindosat = fields.Char('zisindosat',compute='_compute_program')
    program_sum_matahatimu = fields.Char('Matahatimu',compute='_compute_program')


    def _compute_program(self):
        for record in self:
            jml_zisindosat = 0
            wilayahs_l = self.env['program.penyaluran'].sudo().search([('active','=','1'),('pilar_id','=',record.id),('activeweb','=',True),('state','=','approved'),('akad_donasi_id.id','!=','4')])
            jml_zisindosat = len(wilayahs_l);

            jml_matahatimu = 0
            wilayahs_m = self.env['program.penyaluran'].sudo().search([('active','=','1'),('pilar_id','=',record.id),('activeweb','=',True),('state','=','approved'),('akad_donasi_id.id','=','4')])
            jml_matahatimu = len(wilayahs_m);

            record.program_sum_zisindosat = jml_zisindosat;
            record.program_sum_matahatimu = jml_matahatimu;


class Program_Penyaluran (models.Model):
    _name        = 'program.penyaluran'
    _description = 'Program Penyaluran non Zakat'
    _rec_name = 'name'
    _order = 'write_date desc'

    def _image_text(self):
        for record in self:
            gbr = record.image
            if gbr:
                startString = '<p><img src="/'
                endString = '" '
                mySubString=gbr[gbr.find(startString)+len(startString):gbr.find(endString)]
                record.image_social = 'https://zisindosat.org/'+mySubString;

    name = fields.Char(string="Program Penyaluran")
    url = fields.Char(string="url", compute="_link_url")
    image = fields.Html(string="Image")
    image_social = fields.Char(string="Image Social" ,compute='_image_text')
    image_sm = fields.Html(string="Mobile")
    data_pendukung = fields.Binary(string="Data Pendukung", store=True)
    pilar_id = fields.Many2one('ekoziska.pilar', string="Pilar")
    info = fields.Text(string="Info Potongan", store=True )
    mulai = fields.Datetime(string="Tanggal Mulai", default=lambda self:fields.Datetime.now())
    selesai = fields.Datetime(string="Tanggal Selesai")
    tipe = fields.Selection([('perorangan','Perorangan'), ('badan','Badan')], string="Tipe")
    deskripsi = fields.Text(string="Deskripsi")
    deskripsi_html = fields.Html(string="HTML")
    state = fields.Selection([('draft','Draft'), ('approved','Approved'), ('reject','Reject')], string="Status", track_visibility='onchange', default='draft' )
    active = fields.Boolean(string="Active", default=True)
    wilayah_id = fields.Many2one('area.penyaluran', string="Wilayah")
    wilayah_qurban_ids = fields.Many2many('ekoziska.kurban', 'wilayah_qurban_id', string="Wilayah qurban")


    # wilayah_qurban_ids = fields.One2many('ekoziska.kurban', 'wilayah_qurban_id' related='wilayah_id.wilayah_id', string='wilayah Qurban' )

    kab_id = fields.Many2one('area.penyaluran.line', string="Kab/Kota", domain="[('penyaluran_id','=',wilayah_id)]")
    mata_uang = fields.Many2one ('res.currency', string='Mata Uang', store=True)
    # nominal = fields.Integer(string="Nominal")
    nominal = fields.Float(string="Target Nominal", digits=(16, 2))
    nominal_min = fields.Float(string="Minimum Donasi", digits=(16, 2))
    donasi = fields.Float(string="Total Donasi", digits=(16, 2), compute='_nilaidonasi')
    progress_donasi = fields.Float(string="Progress Donasi", digits=(16, 2), compute='_progressdonasi')
    sisa_hari = fields.Char(string="Sisa  Hari", compute='_sisahari')
    akad_donasi_id = fields.Many2one ('akad.donasi', string='Akad Donasi')
    zakat_id = fields.Many2one ('ekoziska.zakat', string='Zakat Type')
    quota_id = fields.Many2one ('program.quota', string='Quota')
    sub_slider = fields.Html(string="Main Slider")
    activeweb = fields.Boolean(string="Active in Web")
    activemobile = fields.Boolean(string="Active in Mobile")
    showinslider = fields.Boolean(string="Show in Slider")
    showinfrontend = fields.Boolean(string="Show in Frontend")
    showinevent = fields.Boolean(string="Show in Mobile Event")

    def _link_url(self):
        for row in self:
            return row.write({'url': slugify(row.name)})


    def _nilaidonasi(self):
        for don in self :
            donasis = self.env['donasi'].sudo().search([('program_penyaluran_id','=',don.id),('state','=','paid')])
            sum_donasi = 0;
            for donas in donasis :
                sum_donasi += donas.idr_nominal;

            don.donasi = float(sum_donasi);

    def _progressdonasi(self):
        for don in self :
            donasis = self.env['donasi'].sudo().search([('program_penyaluran_id','=',don.id),('state','=','paid')])
            sum_donasi = 0;
            for donas in donasis :
                sum_donasi += donas.idr_nominal;

            if don.nominal > 0:
                don.progress_donasi = float(sum_donasi) * 100 / don.nominal;
            else:
                don.progress_donasi = 0

    def _sisahari(self):
        jml_hari = 0;
        for hari in self :
            if hari.mulai and hari.selesai :
                tanggal = datetime.today()
                tanggal_ak = datetime.strptime(str(hari.selesai), '%Y-%m-%d %H:%M:%S')
                jml_hari = tanggal_ak - tanggal;
                hari.sisa_hari = str(jml_hari.days + 1) + " hari"
            else :
                hari.sisa_hari = str(jml_hari) + " hari"

    # @api.multi
    def action_reject(self):
        return self.write({'state': 'reject'})
    
    
    # @api.multi
    def action_set_to_draft(self):
        return self.write({'state': 'draft'})

    # @api.multi
    def action_approved(self):
        return self.write({'state': 'approved'})

    @api.onchange ('pilar_id')
    def _compute_def_info(self):
        if (not self.pilar_id):
            return
        for record in self:
            if (record.info != ""):
                if (record.info is False):
                    record.info = record.pilar_id.info;
                    print ("ok...... info false, diisi data ", self, record, record.info)
                    return
                print ("ok...... info related ada isinya ", self, record, record.info)
                return
            print ("ok...... info related kosong ", self, record, record.info)
            record.info = record.pilar_id.info;

class Program_Quota(models.Model):
    _name = 'program.quota'
    _description = 'Quota for selected Programs'
    _rec_name = 'name'

    name = fields.Char(string="Program Name")
    quota = fields.Integer(string="Quota")
    quantity_donasi = fields.Integer(string="Quantity Donasi")
    sisa_quota = fields.Integer(string="Sisa Quota", compute='_sisaquota')

    def _sisaquota(self):
        self.sisa_quota = self.quota - self.quantity_donasi

class Area_Program_Penyaluran (models.Model):
    _name        = 'area.penyaluran'
    _description = 'Area Program Penyaluran non Zakat'
    _rec_name = 'name'
    _order = 'kode asc'
    
    pulau = fields.Char(string="Pulau")
    kode = fields.Char(string="Kode")
    name = fields.Char(string="zisindosat Wilayah")
    alamat = fields.Char(string="Alamat Kirim Surat")
    kota = fields.Char(string="Kab/Kota")
    negara = fields.Many2one('res.country',string="Negara")
    propinsi = fields.Many2one('res.country.state',string="Propinsi", domain="[('country_id','=',negara)]", store=True)
    kecamatan = fields.Char(string="Kecamatan")
    kelurahan = fields.Char(string="Kelurahan/Desa")
    kodepos = fields.Char(string="Kode Pos")
    website = fields.Char(string="Website")
    telepon = fields.Char(string="NO. TLPN")
    fax = fields.Char(string="Fax")
    email = fields.Char(string="Email")
    active = fields.Boolean(string="Active", default=True)
    wilayah = fields.Boolean(string="wilayah", default=False)
    program_sum_zisindosat = fields.Char('zisindosat',compute='_compute_program')
    program_sum_matahatimu = fields.Char('Matahatimu',compute='_compute_program')
    program_sum_qurbanmu = fields.Char('Qurbanmu',compute='_compute_program')
    pilar1_sum_zisindosat = fields.Char('Pilar 1',compute='_compute_program')
    pilar2_sum_zisindosat = fields.Char('Pilar 2',compute='_compute_program')
    pilar3_sum_zisindosat = fields.Char('Pilar 3',compute='_compute_program')
    pilar4_sum_zisindosat = fields.Char('Pilar 4',compute='_compute_program')
    pilar5_sum_zisindosat = fields.Char('Pilar 5',compute='_compute_program')
    penyaluran_ids = fields.One2many ('area.penyaluran.line', 'penyaluran_id', string='kab/kota', copy=True)



    def _compute_program(self):
        for record in self:
            jml_zisindosat = 0
            wilayahs_l = self.env['program.penyaluran'].sudo().search([('active','=','1'),('wilayah_id','=',record.id),('activeweb','=',True),('state','=','approved'),('akad_donasi_id.id','!=','4'),('akad_donasi_id.id','!=','7')])
            jml_zisindosat = len(wilayahs_l);

            jml_matahatimu = 0
            wilayahs_m = self.env['program.penyaluran'].sudo().search([('active','=','1'),('wilayah_id','=',record.id),('activeweb','=',True),('state','=','approved'),('akad_donasi_id.id','=','4')])
            jml_matahatimu = len(wilayahs_m);

            jml_qurbanmu = 0
            wilayahs_q = self.env['program.penyaluran'].sudo().search([('active','=','1'),('wilayah_id','=',record.id),('activeweb','=',True),('state','=','approved'),('akad_donasi_id.id','=','7')])
            jml_qurbanmu = len(wilayahs_q);

            record.program_sum_zisindosat = jml_zisindosat;
            record.program_sum_matahatimu = jml_matahatimu;
            record.program_sum_qurbanmu = jml_qurbanmu;


            jml_pilar1 = 0
            pilars_l1 = self.env['program.penyaluran'].sudo().search([('pilar_id.id','=','1'),('active','=','1'),('wilayah_id','=',record.id),('activeweb','=',True),('state','=','approved'),('akad_donasi_id.id','!=','4')])
            jml_pilar1 = len(pilars_l1);

            jml_pilar2 = 0
            pilars_l2 = self.env['program.penyaluran'].sudo().search([('pilar_id.id','=','2'),('active','=','1'),('wilayah_id','=',record.id),('activeweb','=',True),('state','=','approved'),('akad_donasi_id.id','!=','4')])
            jml_pilar2 = len(pilars_l2);

            jml_pilar3 = 0
            pilars_l3 = self.env['program.penyaluran'].sudo().search([('pilar_id.id','=','3'),('active','=','1'),('wilayah_id','=',record.id),('activeweb','=',True),('state','=','approved'),('akad_donasi_id.id','!=','4')])
            jml_pilar3 = len(pilars_l3);

            jml_pilar4 = 0
            pilars_l4 = self.env['program.penyaluran'].sudo().search([('pilar_id.id','=','4'),('active','=','1'),('wilayah_id','=',record.id),('activeweb','=',True),('state','=','approved'),('akad_donasi_id.id','!=','4')])
            jml_pilar4 = len(pilars_l4);

            jml_pilar5 = 0
            pilars_l5 = self.env['program.penyaluran'].sudo().search([('pilar_id.id','=','5'),('active','=','1'),('wilayah_id','=',record.id),('activeweb','=',True),('state','=','approved'),('akad_donasi_id.id','!=','4')])
            jml_pilar5 = len(pilars_l5);

            record.pilar1_sum_zisindosat = jml_pilar1;
            record.pilar2_sum_zisindosat = jml_pilar2;
            record.pilar3_sum_zisindosat = jml_pilar3;
            record.pilar4_sum_zisindosat = jml_pilar4;
            record.pilar5_sum_zisindosat = jml_pilar5;

class Area_Program_Penyaluran_line (models.Model):
    _name        = 'area.penyaluran.line'
    _description = 'Area Program Penyaluran non Zakat Line'
    _rec_name = 'name'
    _order = 'kode asc'
    
    penyaluran_id = fields.Many2one('area.penyaluran', string='Area Penyaluran', index=True, required=True, ondelete='cascade')
    blog_id = fields.Many2one('blog.blog', string='Wilayah', index=True, required=False, ondelete='cascade')
    kode = fields.Char(string="Kode")
    name = fields.Char(string="Kab/Kota")
    alamat = fields.Char(string="Alamat Kirim Surat")
    kecamatan = fields.Char(string="Kecamatan")
    kelurahan = fields.Char(string="Kelurahan/Desa")
    kodepos = fields.Char(string="Kode Pos")
    website = fields.Char(string="Website")
    telepon = fields.Char(string="NO. TLPN")
    fax = fields.Char(string="Fax")
    email = fields.Char(string="Email")
    active = fields.Boolean(string="Active", default=True)


class Transaksi_Payable_Program_Penyaluran (models.Model):
    _name        = 'transaksi.penyaluran'
    _description = 'Program Penyaluran'
    
    no_transaksi = fields.Char(string="No Transaksi")
    program_penyaluran_id = fields.Many2one ('program.penyaluran', string='Program Penyaluran', store=True)
    mata_uang = fields.Many2one ('res.currency', string='Mata Uang', store=True)
    nominal = fields.Integer(string="Nominal")
    active = fields.Boolean(string="Active", default=True)

