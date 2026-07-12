from odoo import tools, models, api, fields, _
from datetime import datetime
from pytz import timezone
import time
from odoo.exceptions import Warning, UserError
import requests
import re
import json

class Akad_Donasi (models.Model):
    _name='akad.donasi'
    _description='akad donasi, tipe donasi'
    _rec_name = 'name'
    
    name = fields.Char(string="Akad Donasi")
    is_distribusi_manual = fields.Boolean(string="Alokasi Donasi")
    active = fields.Boolean(string="Active")
    va_code = fields.Char(string="VA Code")
    group = fields.Selection([('donasi','Donasi'),('iuran','Iuran Anggota'),('crowd_funding','Crowd Funding'),('tabungan','Tabungan')], string="Group Donasi")

class Metoda_Pembayaran (models.Model):
    _name='metoda.pembayaran'
    _description='metoda pembayaran donasi'
    _rec_name = 'name'
    
    name = fields.Char(string="Metoda Pembayaran")
    diskripsi = fields.Char(string="Diskripsi")
    penerima_bank = fields.Boolean(string="Pilihan Penerima Bank")
    transfer_validity = fields.Integer(string="Validity", default="24")
    jemput_donasi = fields.Boolean(string="Pilihan Jemput Donasi")
    metoda_ids = fields.Many2many ('res.bank', 'metoda_id', string='Metoda Pembayaran', copy=True,  domain="[('metoda_id.name', '=', name)]")
    active = fields.Boolean(string="Active")
    default = fields.Boolean(string="Default")

class Donatur (models.Model):
    _inherit     = 'res.partner'
    _description = 'res.partner donatur'
    
    is_donatur = fields.Boolean(string="Is a Donatur", default=True)
    tempat_lahir = fields.Char(string="Tempat Lahir")
    tgl_lahir = fields.Date(string="Tanggal Lahir")
    no_ktp = fields.Char(string="No KTP")


class DonaturVirtualAccount (models.Model):
    _inherit     = 'res.partner'
    _description = 'res.partner virtual account'
    
    no_virtual_account = fields.Char(string="No Virtual Account")

    @api.model
    def create(self, values):
        record = super(DonaturVirtualAccount, self).create(values);
        record['no_virtual_account'] = self.env['ir.sequence'].next_by_code('ekoziska.va.seq') or '/'
        return record


# class Akad_Donasi_Rekening (models.Model):
#     _name='akad.donasi.rekening'
#     _description='pembagian rekening berdasarkan akad donasi'
#     _rec_name = 'acc_number'
#     _sql_constraints = [('unique_name','unique(name)','Kombinasi Akad Donasi dan Bank sudah ada. Pilih Bank yang lain.')]
    
#     name = fields.Char(string="Akad Donasi / Bank", compute='_compute_def_name', store=True )
#     akad_donasi_id = fields.Many2one ('akad.donasi', string='Akad Donasi', store=True)
#     acc_number = fields.Many2one ('res.partner.bank', string='Rekening Donasi', store=True)
#     bank_name = fields.Char(string='Bank', related='acc_number.bank_name', store=True )
#     currency = fields.Char(string='Mata Uang', related='acc_number.currency_id.name', store=True )
#     active = fields.Boolean(string="Active")

#     @api.onchange ('akad_donasi_id','acc_number')
#     def _compute_def_name(self):
#         if (not self.akad_donasi_id) and (not self.acc_number):
#             return
#         warning = {}
#         title = False
#         message = False
#         for record in self:
#             name = str(record.akad_donasi_id.name) + str(' / ') + str(record.bank_name)
#             cek = self.env['akad.donasi.rekening'].search([('name','=',name)])
#             print ("cek name: ", name, cek, len(cek))
#             record.name = name;
#             if (len(cek) > 0):
#                 record.name = '';
#                 record.bank_name = '';
#                 record.currency = '';
#                 record.akad_donasi_id = False;
#                 record.acc_number = False;
#                 title   = "Warning"
#                 message = "Kombinasi Akad Donasi dan Bank sudah ada. Pilih Akad Donasi atau Bank yang lain."
#                 warning = {
#                     'title': title,
#                     'message': message,
#                 }
#                 #raise Warning('Kombinasi Akad Donasi dan Bank sudah ada. Pilih Akad Donasi atau Bank yang lain.')
#         if warning:
#             return {'warning': warning}


class Alokasi_Donasi (models.Model):
    _name='ekoziska.alokasi.donasi'
    _description='alokasi donasi'
    
    name = fields.Char(string="Alokasi Donasi")
    default = fields.Boolean(string="Default")
    active = fields.Boolean(string="Active")

class Bank_Tujuan_Donasi (models.Model):
    _inherit='res.bank'
    _description=''
    _order="order asc"

    # @api.multi
    @api.depends('name', 'bic')
    def name_get(self):
        result = []
        for bank in self:
            if bank.bic :
                name = bank.name + (bank.bic and (' - ' + bank.bic) or '')
                result.append((bank.id, name))
        return result
    
    logo = fields.Binary(string="Logo")    
    active = fields.Boolean(string="Active")
    active_va = fields.Boolean(string="Active VA")
    bic_va = fields.Char('VA Code')
    va_fee = fields.Float(string="VA Fee", digits=(8, 2))
    metoda_id = fields.Many2one ('metoda.pembayaran', string='Metoda Pembayaran', store=True ,  domain="[('penerima_bank', '=', '1')]")
    akad_donasi_id = fields.Many2one ('akad.donasi', string='Akad Donasi', store=True)
    rekening = fields.Char('Rekening')
    nama_rekening = fields.Char('Nama Rekening')
    qr = fields.Binary(string="QR Code")
    manual_reconcile = fields.Boolean(string='Manual Reconcile')
    order = fields.Integer(string='Order', default="99")


class Bank_Account_Donasi (models.Model):
    _inherit='res.partner.bank'
    _description=''
    _rec_name='bank_rekening'

    bank_rekening = fields.Char(string="Bank / Rekening", compute='_compute_bank_rekening', store=True )
    active = fields.Boolean(string="Active")
    
    
    @api.depends ('bank_name','acc_number')
    def _compute_bank_rekening(self):
        for record in self:
            if record.bank_name and record.acc_number :
                record.bank_rekening = str(record.bank_name) + ' / ' + str(record.acc_number)


class Donasi (models.Model):
    _name='donasi'
    _description='donasi'
    _rec_name = 'no_transaksi'
    _order = 'tanggal desc'

    def _rate(self):
        for uang in self:
            if uang.mata_uang.name  == 'IDR':
                uang.rate = 1;
            if uang.mata_uang.name  == 'USD':
                rates = self.env['res.currency'].sudo().search([('active','=','1'),('name','=','IDR')])
                uang.rate = rates.rate;

    def _rate_calculate(self):
        for nom in self:
            nom.idr_nominal = nom.nominal * nom.rate;


    no_transaksi = fields.Char(string="No Transaksi", index=True)
    tanggal = fields.Datetime('Tanggal', default=lambda self:fields.Datetime.now())
    donatur_id = fields.Many2one ('res.partner', string='Donatur', store=True)
    akad_donasi_id = fields.Many2one ('akad.donasi', string='Akad Donasi', store=True)
    metoda_pembayaran_id  = fields.Many2one ('metoda.pembayaran', string='Metoda Pembayaran', store=True)
    zakat_id = fields.Many2one('ekoziska.zakat', string='Jenis Zakat', store=True)

    email_donatur = fields.Char(string='Email Donatur', related='donatur_id.email', store=True )
    telepon_donatur = fields.Char(string='Telepon Donatur', related='donatur_id.phone', store=True )
    nama = fields.Char(string="Nama")
    atas_nama = fields.Char(string="Atas Nama")
    
#     bank_tujuan_id  = fields.Many2one ('res.bank', string='Bank', store=True)
#     akad_donasi_rekening_id  = fields.Many2one ('res.partner.bank', string='Rekening', store=True)

    bank_tujuan_id  = fields.Char(string='Bank')
    nama_pemilik_rekening = fields.Char(string='Nama Pemilik Rekening')
    akad_donasi_rekening_id  = fields.Char(string='Rekening')
    mata_uang = fields.Many2one ('res.currency', string='Mata Uang', store=True)

    nominal = fields.Float(string="Nominal" , digits=(16, 2))
    rate = fields.Float(string="rate" , digits=(16, 2))
    idr_nominal = fields.Float(string="IDR Nominal" , digits=(16, 2))
    va_fee = fields.Float(string="Fee" , digits=(8, 2))
    net_nominal = fields.Float(string='Net Nominal', compute='_compute_net', store=True)

    lokasi_jemput_zakat = fields.Char(string="Lokasi Jemput Donasi")
    is_distribusi_manual = fields.Boolean(string="Alokasi Donasi")
    alokasi_donasi_id = fields.Many2one ('ekoziska.alokasi.donasi', string='Alokasi Donasi', store=True)
    program_penyaluran_id = fields.Many2one ('program.penyaluran', string='Program Penyaluran', store=True)
    state = fields.Selection([('draft','Draft'), ('cancel','Cancel'), ('confirm','Confirm'), ('reconcile','Reconciled'), ('paid','Paid')], string="Status", default='draft')
    tanggal_bayar = fields.Datetime('Tanggal Bayar')
    validity = fields.Integer('Lama Validity')
    tanggal_akhir_bayar = fields.Datetime('Tanggal Akhir Bayar')
    source = fields.Char(string="Source")
    jns_qurban = fields.Many2one('ekoziska.jenis.kurban', string='Qurban')
    product_qurban = fields.Many2one('product.template', string='Produk Qurban')
    harga_qurban = fields.Float(related='product_qurban.list_price', string='Harga Qurban')
    val_qurban = fields.Float(string='Nominal Qurban', compute='_compute_qurban')
    jml_qurban = fields.Integer('Jml')
    btk_qurban = fields.Many2one('ekoziska.bentuk.kurban', string='Bentuk Qurban')
    kado = fields.Float(string='Kado', compute='_compute_kado')
    hewan_qurban = fields.Binary('Hewan Qurban')


    def reconcile_donasi(self,data):
        return super(Donasi, self).create(data)



    def _compute_kado(self):
        for nom in self:
            if nom.jml_qurban > 0:
                nom.kado = nom.nominal - (nom.harga_qurban * nom.jml_qurban);
            else:
                nom.kado = 0

    def _compute_qurban(self):
        for nom in self:
            if nom.jml_qurban > 0:
                nom.val_qurban = nom.harga_qurban * nom.jml_qurban;
            else:
                nom.val_qurban = 0

    @api.depends('idr_nominal')
    def _compute_net(self):
        for nom in self:
            nom.net_nominal = nom.idr_nominal - nom.va_fee;

    @api.model
    def send_followup_mail(self, ids=None):
        j = self.env['jam.class']
        jm = j.jam
        jam = jm()
        tgl = datetime.strptime(jam, "%Y-%B-%d %H:%M:%S")

        donasis = self.env['donasi.receivable.virtual.account'].sudo().search([('state','=','confirm'),('tanggal_akhir_bayar','>',jam)])
        for don in donasis :
            tanggal_akhir_bayar_sms = don.tanggal_akhir_bayar;
            telepon_donatur = don.telepon_donatur;
            email_donatur = don.email_donatur;

            # send SMS
            value = '{0:,}'.format(int(donasis.nominal))
            message = self.env['zisindosat.sms'].sudo().search([('name','=','donasi')])
            sms_message = message.sms + ' ' + str(donasis.mata_uang.symbol) + ' ' + str(value) + ' ke ' + donasis.bank_tujuan_id + ' ' + donasis.akad_donasi_rekening_id + ' sebelum ' + str(tanggal_akhir_bayar_sms);
            url="http://sms255.xyz/sms/smsreguler.php?username=hypur&password=zisindosat!&key=553e38981c014eff2ff00409dcb0ae62&number="+telepon_donatur+"&message="+sms_message;
            # url="http://api.cakraflash.com:8000/api/sendsms?user=cfpin01&password=kT2Wk6yx&senderid=apapun&message="+sms_message+"&msisdn="+telepon_donatur;
            # print url;
            # status = requests.get(url).text

            # send E-mail
            mails = self.env['mail.mail']
            mailing = self.env['mail.template'].sudo().search([('name','=','zisindosat')])
            test_emails = tools.email_split(email_donatur)
            body_html = "<div style='font-size:13px;font-family:&quot;Lucida Grande&quot;, Helvetica, Verdana, Arial, sans-serif;color: rgb(51, 55, 58); font-family: &quot;Open Sans&quot;, Arial, sans-serif; font-size: 18px; margin: 0px; padding: 0px;'> \
                            <span>"+ donasis.donatur_id.name +", terima kasih atas donasi Anda untuk campaign "+ donasis.akad_donasi_id.name +".&nbsp;</span> \
                            <br/> \
                            <br/> \
                            <span>Mohon segera transfer sebelum:</span> \
                            <br/>\
                            <span><b style='font-weight:bold;margin: 0px; padding: 0px;'> "+ tanggal_akhir_bayar_sms +" </b></span> \
                            <br/> \
                            <br/> \
                            <blockquote style='border-style:none none none solid;padding:9px 18px 9px 18px;border-left-color:rgb(249, 249, 249);border-left-width:5px;font-size:16.25px;margin-bottom: 0px; margin-left: 40px; padding: 0px; border: 4px none rgb(246, 246, 246);'></blockquote> \
                            <b></b> \
                        </div> \
                        <h2 style='margin:18px 0 9px 0;font-size:20px;color:inherit;line-height:1.1;font-weight:bold;font-family: proxima-nova, HelveticaNeue-Light, &quot;Helvetica Neue Light&quot;, &quot;Helvetica Neue&quot;, Helvetica, Arial, &quot;Lucida Grande&quot;, sans-serif; line-height: 1.4; color: rgb(48, 55, 61); font-weight: 500; font-size: 30px; margin: 0px 0px 25px; padding: 0px;'> \
                            <b style='font-weight:bold;color: rgba(0, 0, 0, 0.87); font-family: &quot;Open Sans&quot;, Arial, sans-serif; margin: 0px; padding: 0px;'>Lakukan Transfer sebesar:</b> \
                            <br/> \
                            <span style='color: rgba(0, 0, 0, 0.87); font-family: &quot;Open Sans&quot;, Arial, sans-serif; margin: 0px; padding: 0px;'> \
                                <b style='font-weight:bold;margin: 0px; padding: 0px;'> Rp."+value + " </b> \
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
                                <span><b>No Rek. "+ donasis.akad_donasi_rekening_id +" </b></span> \
                                <br/> \
                                <span> \
                                    <b style='font-weight:bold;margin: 0px; padding: 0px;'>a.n name "+ donasis.donatur_id.name +" </b> \
                                </span> \
                                <br/> \
                        </div>"

            if mailing.body_html :
                body_html = body_html + mailing.body_html
            else :
                body_html = body_html



            for test_mail in test_emails:
                mail_values = {
                    'email_from': mailing.email_from,
                    # 'reply_to': mailing.reply_to,
                    'email_to': test_mail,
                    'subject': mailing.name,
                    'body_html': body_html,
                    # 'notification': True,
                    # 'mailing_id': mailing.id,
                    # 'attachment_ids': [(4, attachment.id) for attachment in mailing.attachment_ids],
                    'auto_delete': True,
                }

                mail = self.env['mail.mail'].create(mail_values)
                mails |= mail
            mails.send()
        

class DonasiReceivable (models.Model):
    _name='donasi.receivable.virtual.account'
    _description='donasi receivable virtual account'
    _rec_name = 'no_transaksi'
    _order = 'tanggal desc'

    no_transaksi = fields.Char(string="No Transaksi", index=True)
    tanggal = fields.Datetime('Tanggal', default=lambda self:fields.Datetime.now())
    donatur_id = fields.Many2one ('res.partner', string='Donatur', store=True)
    akad_donasi_id = fields.Many2one ('akad.donasi', string='Akad Donasi', store=True)
    metoda_pembayaran_id  = fields.Many2one ('metoda.pembayaran', string='Metoda Pembayaran', store=True)
    zakat_id = fields.Many2one('ekoziska.zakat', string='Jenis Zakat', store=True)

    email_donatur = fields.Char(string='Email Donatur', related='donatur_id.email', store=True )
    telepon_donatur = fields.Char(string='Telepon Donatur', related='donatur_id.phone', store=True )
    nama = fields.Char(string="Nama")
    atas_nama = fields.Char(string="Atas Nama")
    
#     bank_tujuan_id  = fields.Many2one ('res.bank', string='Bank', store=True)
#     akad_donasi_rekening_id  = fields.Many2one ('res.partner.bank', string='Rekening', store=True)

    bank_tujuan_id  = fields.Char(string='Bank')
    nama_pemilik_rekening = fields.Char(string='Nama Pemilik Rekening')
    akad_donasi_rekening_id  = fields.Char(string='Rekening')
    
    mata_uang = fields.Many2one ('res.currency', string='Mata Uang', store=True)
    nominal = fields.Float(string="Nominal" , digits=(16, 2))
    rate = fields.Float(string="rate" , digits=(16, 2), compute='_rate')
    idr_nominal = fields.Float(string="IDR Nominal" , digits=(16, 2), compute='_rate_calculate')
    lokasi_jemput_zakat = fields.Char(string="Lokasi Jemput Donasi")
    is_distribusi_manual = fields.Boolean(string="Alokasi Donasi")
    alokasi_donasi_id = fields.Many2one ('ekoziska.alokasi.donasi', string='Alokasi Donasi', store=True)
    program_penyaluran_id = fields.Many2one ('program.penyaluran', string='Program Penyaluran', store=True)
    state = fields.Selection([('draft','Draft'), ('cancel','Cancel'), ('confirm','Confirm'), ('reconcile','Reconciled'), ('paid','Paid')], string="Status", default='draft')
    tanggal_bayar = fields.Datetime('Tanggal Bayar')
    validity = fields.Integer('Lama Validity')
    tanggal_akhir_bayar = fields.Datetime('Tanggal Akhir Bayar')
    # tanggal_aktual_bayar = fields.Datetime('Tanggal Aktual Bayar')
    source = fields.Char(string="Source")
    jns_qurban = fields.Many2one('ekoziska.jenis.kurban', string='Qurban')
    product_qurban = fields.Many2one('product.template', string='Produk Qurban')
    harga_qurban = fields.Float(related='product_qurban.list_price', string='Harga Qurban')
    val_qurban = fields.Float(string='Nominal Qurban', compute='_compute_qurban')
    jml_qurban = fields.Integer('Jml')
    btk_qurban = fields.Many2one('ekoziska.bentuk.kurban', string='Bentuk Qurban')
    kado = fields.Float(string='Kado', compute='_compute_kado')
    manual_reconcile = fields.Boolean(string='Manual Reconcile', compute='_compute_reconcile', store=True )

    # @api.multi
    def open_reconcile(self):
        self.ensure_one()
        compose_form = self.env.ref('ekoziska.donasi_reconcile_form', False)
 
        domain = [('id', '=', self.id)]
        return {
            'name': _('Donasi Reconcile'),
            'type': 'ir.actions.act_window',
            'view_mode': 'form',
            'view_type': 'form',
            'res_model': 'donasi.receivable.virtual.account',
            'views': [(compose_form.id, 'form')],
            'view_id': compose_form.id,
            'res_id': self.id,
            'context': "{'default_res_model': '%s','default_res_id': %d}" % (self._name, self.id),
            'target': 'new'
        }

    # @api.multi
    def action_reconcile(self):
        # self.ensure_one()
        self.send_reconcile_mail()

        donasis = self.env['donasi'].sudo().search([('no_transaksi','=',self.no_transaksi)])
        for don in donasis :
            # print ('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',don.no_transaksi,don.donatur_id.name,self.tanggal_bayar)
            don.tanggal_bayar = self.tanggal_bayar
            don.state = "paid"
            mobile_no = don.telepon_donatur
            nominal = don.nominal

            self.env['gateway_setup_giftdata'].send_giftdata_link(mobile_no,nominal)

        if donasis :
            self.unlink();


    @api.model
    def send_reconcile_mail(self, ids=None):
        j = self.env['jam.class']
        jm = j.jam
        jam = jm()
        tgl = datetime.strptime(jam, "%Y-%B-%d %H:%M:%S")

        # donasis = self.env['donasi.receivable.virtual.account'].sudo().search([('state','=','confirm'),('tanggal_akhir_bayar','>',jam)])
        for don in self :
            tanggal_akhir_bayar_sms = don.tanggal_akhir_bayar;
            telepon_donatur = don.telepon_donatur;
            email_donatur = don.email_donatur;

            # send SMS
            value = '{0:,}'.format(int(don.nominal))
            message = self.env['zisindosat.sms'].sudo().search([('name','=','receive_donasi')])
            sms_message = message.sms;
            gateway_url_id = self.env['gateway_setup'].sudo().search([('active','=', True)],limit=1)
            send_url = gateway_url_id.gateway_url
            url = send_url.replace('{mobile}',telepon_donatur).replace('{message}',sms_message)
            try:
                status = requests.get(url).text
            except:
                pass

            # WhatsApp
            wa = self.env['zisindosat.whatsapp'].sudo().search([('name','=','receive_donasi')])
            wa_message = wa.whatsapp;

            waurl = self.env['gateway_setup_whatsapp'].sudo().search([('active','=', True)],limit=1)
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
            mails = self.env['mail.mail']
            mailing = self.env['mail.template'].sudo().search([('name','=','receive_donasi')])
            test_emails = tools.email_split(email_donatur)

            body_html = "<div><h3>Assalamu'alaikum " + don.donatur_id.name + ",</h3></div> \
                                        <br/> \
                                        <div><p>Terimakasih, transfer " + don.akad_donasi_id.name + " anda"
            if don.program_penyaluran_id:
                body_html += " untuk program " + don.program_penyaluran_id.name + " telah kami terima."
            else:
                body_html += "."
            body_html += "</p><br/><b>Semoga Allah memberi ganjaran dan kesucian bagimu, dan keberkahan atas harta yang masih ada.</b>"

            if mailing.body_html :
                body_html = body_html + mailing.body_html
            else :
                body_html = body_html

            for test_mail in test_emails:
                mail_values = {
                    'email_from': mailing.email_from,
                    # 'reply_to': mailing.reply_to,
                    'email_to': test_mail,
                    'subject': mailing.name,
                    'body_html': body_html,
                    # 'notification': True,
                    # 'mailing_id': mailing.id,
                    # 'attachment_ids': [(4, attachment.id) for attachment in mailing.attachment_ids],
                    'auto_delete': True,
                }

                mail = self.env['mail.mail'].create(mail_values)
                mails |= mail
            mails.send()

    @api.depends('bank_tujuan_id','akad_donasi_rekening_id')
    def _compute_reconcile(self):
        for bank in self:
            banks = self.env['res.bank'].sudo().search([('active','=','1'),('rekening','=',bank.akad_donasi_rekening_id)])
            for bn in banks :
                bank.manual_reconcile = bn.manual_reconcile;
                # print('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_bank',bank.akad_donasi_rekening_id,bn.manual_reconcile)

    def _compute_kado(self):
        for nom in self:
            if nom.jml_qurban > 0:
                nom.kado = nom.nominal - (nom.harga_qurban * nom.jml_qurban);
            else:
                nom.kado = 0

    def _compute_qurban(self):
        for nom in self:
            if nom.jml_qurban > 0:
                nom.val_qurban = nom.harga_qurban * nom.jml_qurban;
            else:
                nom.val_qurban = 0


    def _rate(self):
        for uang in self:
            if uang.mata_uang.name  == 'IDR':
                uang.rate = 1;
            if uang.mata_uang.name  == 'USD':
                rates = self.env['res.currency'].sudo().search([('active','=','1'),('name','=','IDR')])
                uang.rate = rates.rate;

    def _rate_calculate(self):
        for nom in self:
            nom.idr_nominal = nom.nominal * nom.rate;

    @api.model
    def delete_expired_donate(self, ids=None):
        j = self.env['jam.class']
        jm = j.jam
        jam = jm()
        tgl = datetime.strptime(jam, "%Y-%B-%d %H:%M:%S")

        rev_donasis = self.env['donasi.receivable.virtual.account'].sudo().search([('state','=','confirm'),('tanggal_akhir_bayar','<',jam)])
        for don_rev in rev_donasis :
            don_rev.unlink();


        donasis = self.env['donasi'].sudo().search([('state','=','confirm'),('tanggal_akhir_bayar','<',jam)])
        for don in donasis :
            don.write({'state': 'cancel'});
