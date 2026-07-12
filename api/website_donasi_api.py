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
# from flask import redirect

class Website_donasi_api (http.Controller):
    def send_notification(token, title, message, program, user_id, type, time):
        post_data = {"to": token,
                     "data": {"title": title,
                              "message": message,
                              "program_id": program,
                              "user_id": user_id,
                              "notify_type": type,
                              "time": time}
                     }

        header_data = {
            'Authorization': 'key=AAAAfowaJPg:APA91bEFr1TsyRJmMZRN0lihqf8RKHpyh7gkJ_peSoKzCkgYr-aGmtEhZpMkbDjYEQ1j9RCb49oA8JJ6SrEiqSbE1EaX9Eyt01bTLcuKUzN_1lNY0f75ULIOu-O-SsDN5eMtwLYYHrFz',
            # 'Authorization': 'key=AAAArjwnJTg:APA91bHu3NpFqmWXsBlpEZF9pey5PEyV73J0WhImTLUmiT6u1yMtL2xt7bb0hD_pYHIHPkXLoFK2HoDuUQ60xIuJzrujbNYO8uK7AVmV6YUeCwWJc91T2qA85MY0yYgPAUpNr0sHGgVI',
            # 'Authorization': 'key=AAAArjwnJTg:APA91bHu3NpFqmWXsBlpEZF9pey5PEyV73J0WhImTLUmiT6u1yMtL2xt7bb0hD_pYHIHPkXLoFK2HoDuUQ60xIuJzrujbNYO8uK7AVmV6YUeCwWJc91T2qA85MY0yYgPAUpNr0sHGgVI',
            # 'Authorization': 'key=AAAAFWELB6o:APA91bGqRQ4IHqy8855iXtRMr2SjWpFGpxORg87D-E49P2uMLDkRwLVpetRQsTTqa4S9bRCPyEpDpIQtNbl3KFR3YUiu7LAnvOzdkxVUqjobYF470fKKsuwUwywut0UGeM8uLB1NjSmv',
            # 'Authorization': 'key=AAAAcI7FOtw:APA91bEuRIenw5gZkeBrXW1wqT8fGFlpLxJvF3cpSmAc2rNralvXQ78bSLDQGhpTrraJWVHYkg-IMmSITlT_WUyBzH-4PoYQKJIfOYG3j4CqnTLnlyptjjMxZyIKB2_La-z2HN-RBEqy',
            'Content-Type': 'application/json'}

        print(post_data)
        r = requests.post('https://fcm.googleapis.com/fcm/send',
                          data=json.dumps(post_data),
                          headers=header_data)

        # print('\n\nStatus: %d'.format(r.status_code))
        # print('TOTAL_TIME: %f'.format(r.elapsed.total_seconds()))
        print(r.text)
        # return

    def dateTimezoneApply(self, _date):
        if _date:
            # fmt = "%Y-%B-%d %H:%M:%S"
            fmt = "%Y-%m-%d %H:%M:%S"
            tgl = datetime.datetime.strptime(_date, fmt) #.date()
            tanggal = tgl + datetime.timedelta(hours=+7)
            return tanggal
        else:
            return False


    @http.route('/api/v1/donasi', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def donasi_api_view(self, **post):
        j = request.env['jam.class']
        curr_user = request.env.user;
        login = post.get('login')
        token = post.get('token')

        donasi = []
        users = request.env['res.users'].sudo().search([('device_token','=',token)])
        if users and token :
            if not login:
                login = "%"
                login_sign = "like"
            else:
                login_sign = "="

            login_sign = "="
            program_id = post.get('program')
            if not program_id:
                program_id = "%"
                program_sign = "like"
            else:
                program_id = int(program_id)
                program_sign = "="

            status = post.get('status')
            if not status:
                status = "%"
                status_sign = "like"
            else:
                status_sign = "="

            if post.get('akad_donasi'):
                akad_donasi = int(post.get('akad_donasi'))
                akad_donasi_sign = "="
            else:
                akad_donasi = "%"
                akad_donasi_sign = "like"

            donasis = request.env['donasi'].sudo().search([('email_donatur', login_sign, login),
                                                           ('state', status_sign, status),
                                                           ('program_penyaluran_id', program_sign, program_id),
                                                            ('akad_donasi_id', akad_donasi_sign, akad_donasi)
                                                           ], order = 'tanggal_bayar desc')

            donasi = []
            for don in donasis:
                programName = ''
                if don.program_penyaluran_id:
                    programName = str(don.program_penyaluran_id.name)
                else:
                    if don.akad_donasi_id == 1:
                        if don.zakat_id:
                            programName = str(don.zakat_id.name)
                        else:
                            programName = str(don.akad_donasi_id.name)
                    else:
                        programName = str(don.akad_donasi_id.name)
                data = {
                        "no_transaksi"     : str(don.no_transaksi),
                        "tanggal"          : str(self.dateTimezoneApply(don.tanggal)),
                        # "donatur"       : str(don.donatur_id.name),
                        "akad_donasi"   : str(don.akad_donasi_id.name),
                        # "email" : str(don.email_donatur),
                        # "telepon"  : str(don.telepon_donatur),
                        # "nama"             : str(don.nama),
                        "atas_nama"        : str(don.atas_nama),
                        "bank"             : str(don.bank_tujuan_id),
                        "rekening" : str(don.akad_donasi_rekening_id),
                        "currency"        : str(don.mata_uang.name),
                        "nominal"          : str(int(don.nominal)),
                        "program_id"       : str(don.program_penyaluran_id.id),
                        "program_name"     : programName,
                        "tanggal_expired"   : str(self.dateTimezoneApply(don.tanggal_akhir_bayar)),
                        "tanggal_bayar"  : str(self.dateTimezoneApply(don.tanggal_bayar)),
                        "status": str(don.state)
                }

                donasi.append(data)
        return Response(json.dumps(donasi))

    @http.route('/donasi_summary_cf_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def donasi_summary_cf_api_view(self, **get):
        cr, uid, context = request.cr, request.uid, request.context

        prg = 0
        nominal = 0
        donatur = 0

        sql = "select count(*) prg " \
              "from program_penyaluran " \
              "where akad_donasi_id = 4 and active = True and state = 'approved'"
        cr.execute(sql)
        for pro in cr.dictfetchall():
            prg = pro["prg"]

        sql = "select sum(nominal) nominal " \
              "from donasi " \
              "where akad_donasi_id = 4 and state = 'paid' "
        cr.execute(sql)
        for pro in cr.dictfetchall():
            nominal = pro["nominal"]
        if not nominal:
            nominal = 0

        cr.execute("SELECT COUNT(DISTINCT(donatur_id))as jml FROM donasi where state = 'paid' and akad_donasi_id = 4")
        for pro in cr.dictfetchall():
            donatur = pro["jml"]

        program = []

        data = {"program": prg,
                "nominal": nominal,
                "donatur": donatur,}

        program.append(data);

        return Response(json.dumps(program))

    # api donasi android
    @http.route('/pemberian_donasi_api', type='http', auth='public', methods=['GET'], csrf=False, website=True, content = 'noindex' , sitemap=False)
    def pemberian_donasi_api(self, **get):
        pemberian = []
        j = request.env['jam.class']
        source = get.get('source')
        email = get.get('email')        # mandatory
        nama = get.get('nama')          # mandatory
        telepon = get.get('telepon')    # mandatory
        atas_nama = get.get('atas_nama')
        mata_uang = get.get('mata_uang')# mandatory
        bank_id = get.get('bank_id')
        nominal = get.get('nominal')    # mandatory
        program_id = get.get('program_id')
        zakat_id = get.get('zakat_id')
        curr_user = request.env.user
        pembayaran = request.env['metoda.pembayaran'].sudo().search([('name','=','Virtual Account'),('active','=','1')])
        validity = int(pembayaran.transfer_validity);

        if not nama :
            return  Response(json.dumps({"status": "failed", "description": "Parameter 'nama' must be supplied"}))
        if not email :
            return  Response(json.dumps({"status": "failed", "description": "Parameter 'email' must be supplied"}))
        if not telepon :
            return  Response(json.dumps({"status": "failed", "description": "Parameter 'telepon' must be supplied"}))
        if not mata_uang :
            return  Response(json.dumps({"status": "failed", "description": "Parameter 'mata_uang' must be supplied"}))
        if not nominal :
            return  Response(json.dumps({"status": "failed", "description": "Parameter 'nominal' must be supplied"}))
        if not bank_id :
            return  Response(json.dumps({"status": "failed", "description": "Parameter 'bank' must be supplied"}))

        if not source :
            source = 'android';
        if not atas_nama :
            atas_nama = nama;

        # jam server
        jm = j.jam
        jam_svr = jm()
        tgl = datetime.datetime.strptime(jam_svr, "%Y-%B-%d %H:%M:%S")
        tanggal_akhir_bayar_web = tgl + datetime.timedelta(hours=validity)
        tanggal_akhir_bayar_sms = tanggal_akhir_bayar_web # tgl + datetime.timedelta(days=2)
        tanggal_akhir_bayar_sms = tanggal_akhir_bayar_sms.strftime('%d %b %Y')

        #jam database
        jam = tgl + datetime.timedelta(hours=-7)
        jam_end = jam + datetime.timedelta(hours=validity)

        donatur_vals = {
            'name': nama,
            'email': email,
            'mobile': telepon,
            'phone': telepon,
            'customer': True,
        }
        groups = request.env['res.groups'].sudo().search([('name','=','Public')])
        action = request.env['ir.actions.actions'].sudo().search([('name','=','Website Homepage')])
        donatur = request.env['res.partner'].sudo().search([('email','=',donatur_vals['email'])])
        nominal = int(str(nominal.replace(',','')))
        bank_name = request.env['res.bank'].sudo().search([('id','=',bank_id),('active','=','1')])
        currency = request.env['res.currency'].sudo().search([('name','ilike',mata_uang),('active','=','1')])
        program_name = ""
        min_nominal = 0
        campaign_email = ""
        if program_id is not None:
            program_penyaluran = request.env['program.penyaluran'].sudo().search(
                [('id', '=', program_id), ('active', '=', '1')])
            program_name = program_penyaluran.name
            min_nominal = program_penyaluran.nominal_min

            campaign_emails = request.env['res.users'].sudo().search([('id','=',program_penyaluran.create_uid.id)])
            campaign_email = campaign_emails.email

            if min_nominal > 0:
                if nominal < min_nominal:
                    data = {
                        "nama" : "",
                        "email" : "",
                        "telepon" : "",
                        "atas_nama" : "",
                        "bank_tujuan": "",
                        "no_rekening": "",
                        "mata_uang" : "",
                        "nominal": "",
                        "akad_donasi": "",
                        "program" : "",
                        "tanggal_kadaluarsa" : ""
                    }
                    pemberian.append(data);
                    return Response(json.dumps(pemberian))

            ad = request.env['akad.donasi'].sudo().search([('id','=',program_penyaluran.akad_donasi_id.id),('active','=','1')])
            adid = ad.id
            adname = ad.name
            program_penyaluran_name = program_penyaluran.name

            if program_penyaluran.quota_id:
                program_quota = request.env['program.quota'].sudo().search([('id', '=', program_penyaluran.quota_id.id)])
                if program_quota.quota <= program_quota.quantity_donasi:
                    data = {
                        "nama": "",
                        "email": "",
                        "telepon": "",
                        "atas_nama": "",
                        "bank_tujuan": "",
                        "no_rekening": "",
                        "mata_uang": "",
                        "nominal": "",
                        "akad_donasi": "",
                        "program": "",
                        "tanggal_kadaluarsa": ""
                    }
                    pemberian.append(data);
                    return Response(json.dumps(pemberian))
        else:
            program_id = 0
            adid = 1
            adname = "Zakat"
            program_penyaluran_name = ""

        pembayaran = request.env['metoda.pembayaran'].sudo().search([('name','=','Virtual Account'),('active','=','1')])

        donatur_eksisting = True
        if (len(donatur) == 0 ):
            donatur = request.env['res.partner'].sudo().create(donatur_vals)
            user_vals = {
                'name': nama,
                'login': email,
                'password': 'P4ssw0rd',
                'partner_id': donatur[0].id,
                'employee': False,
                'tz': 'Asia/Jakarta',
                'action_id': action[0].id,
            }
            users = request.env['res.users'].sudo().create(user_vals)
            donatur_eksisting = False

        bank_tujuan = bank_name.name +' ('+ bank_name.bic +')';
        va_bank_code = bank_name.bic_va;
        va_fee = bank_name.va_fee;
        va_phone = donatur['no_virtual_account'];

        va = va_int = va_str = '';
        if va_bank_code and va_phone :
            va = va_bank_code + ' ' + va_phone;
            va_int = va_bank_code + va_phone;
            va_str = str(va_int)

        rate = 1;
        if currency.name  == 'IDR':
            rate = 1;
        if currency.name  == 'USD':
            rates = request.env['res.currency'].sudo().search([('active','=','1'),('name','=','IDR')])
            rate = rates.rate;

        idr_nominal = float(nominal) * float(rate);

        no_transaksi = request.env['ir.sequence'].sudo().next_by_code('ekoziska.donasi.seq') or ' '

        validity = pembayaran.transfer_validity;
        if adid == 4:
            nama_pemilik_rekening = 'Matahatimu - ' + nama
        else:
            nama_pemilik_rekening = 'zisindosat - ' + nama
        donasi_vals = {
            'no_transaksi' : no_transaksi,
            'donatur_id': donatur[0].id,
            'akad_donasi_id': adid,
            'metoda_pembayaran_id' : pembayaran.id,
            'nama' : nama,
            'atas_nama' : atas_nama,
            'bank_tujuan_id' : bank_tujuan,
            'nama_pemilik_rekening' : nama_pemilik_rekening,
            'akad_donasi_rekening_id' : va_int,
            'zakat_id' : zakat_id,
            'mata_uang' : currency.id,
            'nominal': nominal,
            'rate': rate,
            'idr_nominal': idr_nominal,
            'va_fee': va_fee,
            'program_penyaluran_id': int(str(program_id)),
            'validity' : validity,
            'telepon_donatur': telepon,
            'state' : 'confirm',
            'tanggal_akhir_bayar' : jam_end,
            'source' : source,
        }

        donasis = request.env['donasi'].sudo().create(donasi_vals)
        donasisrcv = request.env['donasi.receivable.virtual.account'].sudo().create(donasi_vals)
        if program_id:
            if program_penyaluran.quota_id:
                if program_quota:
                    if min_nominal:
                        value_quota = program_quota.quantity_donasi + divmod(idr_nominal, min_nominal)[0]
                    else:
                        value_quota = program_quota.quantity_donasi + 1
                    quota_val = {'quantity_donasi': value_quota}
                    program_quota.write(quota_val)

        norek = str(donasis.akad_donasi_rekening_id)    
        akad_donasi_rekening_id_text = norek[0:4] + "." + norek[4:8] + "." + norek[8:12] + "." + norek[12:16];

        email_donatur = donasis.email_donatur;

        value = '{0:,}'.format(int(nominal))
        message_format = request.env['zisindosat.sms'].sudo().search([('name', '=', 'donasi')])
        message = message_format.sms + ' ' + str(currency.symbol) + ' ' + str(value) + ' ke ' + bank_tujuan + ' ' + akad_donasi_rekening_id_text + ' sebelum ' + str(tanggal_akhir_bayar_sms);
        # push notification
        user = request.env['res.users'].sudo().search([('login','=',email)])
        if user:
            token = user.device_token # 'APA91bEWDU8II1ESnhNPiWO2bKFOvnhHDut8FU87AwqcvFSgMwFfVAYFwNP2ZuouhM3mKxAEpbf12j1Q1S35hOqpRJkM1Gp0FUiACWGsd6wTe8SM_4hvpZiehvZhvVkwiwSTF0R7MsMm'
            title = 'Rencana Donasi'
            # message = "Alhamdulillah. Terima kasih atas rencana donasi nya pada program " + program_name + \
            #           ". Silahkan transfer " + currency.id + " " + nominal + " ke " + bank_tujuan + " nomer rekening " + va_int + "."
            user_id = str(user.login)
            notify_type = "transaction"
            time = str(datetime.datetime.now().astimezone(timezone('Asia/Jakarta')))
            Website_donasi_api.send_notification(token, title, message, program_name, user_id, notify_type, time)

        # send SMS

        gateway_url_id = request.env['gateway_setup'].sudo().search([('active','=', True)],limit=1)
        send_url = gateway_url_id.gateway_url
        url = send_url.replace('{mobile}',telepon_donatur).replace('{message}',message)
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

        body_bank = []
        for row in bank_metodas :
            html_bank = "<br/><br/>"+ row.metoda_bayar +"<br/>"+row.diskripsi;
            body_bank.append(html_bank);

        body_pembayaran = body_bank[0] + body_bank[1] + body_bank[2];        
        body_html = "<div style='font-size:13px;font-family:&quot;Lucida Grande&quot;, Helvetica, Verdana, Arial, sans-serif;color: rgb(51, 55, 58); font-family: &quot;Open Sans&quot;, Arial, sans-serif; font-size: 18px; margin: 0px; padding: 0px;'> \
                        <span>Assalaumu'alaikum "+ donasis.donatur_id.name +", terima kasih atas donasi anda"
        if donasis.program_penyaluran_id:
            body_html += " untuk campaign "+ donasis.program_penyaluran_id.name +".&nbsp;</span>"
        else:
            body_html += "."

        body_html += "<br/> \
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
                            <span><b>No Rek. "+ akad_donasi_rekening_id_text +" </b></span> \
                            <br/> \
                            <span> \
                                <b style='font-weight:bold;margin: 0px; padding: 0px;'>Atas Nama "+ donasis.nama_pemilik_rekening +" </b> \
                            </span> \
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

        partner_virtuals = request.env['res.partner.bank'].sudo().search([('sanitized_acc_number','=',va_str)])
        if not partner_virtuals :
            virtual_vals = {
                    'acc_number': va,
                    'currency_id': currency.id,
                    'display_name': atas_nama,
                    'bank_name': bank_name.name,
                    'bank_id': bank_name.id,
                    'bank_bic': bank_name.bic,
                    'acc_type': 'bank',
                    'partner_id': donatur[0].id,
                    'sanitized_acc_number': va,
                    'sequence': 1,
                    'active': 1,
                }

            virtuals = request.env['res.partner.bank'].sudo().create(virtual_vals)

        if donasis.program_penyaluran_id:
            programName = str(donasis.program_penyaluran_id.name)
        else:
            if donasis.akad_donasi_id == 1:
                if donasis.zakat_id:
                    programName = str(donasis.zakat_id.name)
                else:
                    programName = str(donasis.akad_donasi_id.name)
            else:
                programName = str(donasis.akad_donasi_id.name)
        data = {
                "no_transaksi"     : str(donasis.no_transaksi),
                "tanggal"          : str(self.dateTimezoneApply(donasis.tanggal)),
                "donatur"       : str(donasis.donatur_id.name),
                "akad_donasi"   : str(donasis.akad_donasi_id.name),
                "email" : str(donasis.email_donatur),
                "telepon"  : str(donasis.telepon_donatur),
                "nama"             : str(donasis.nama),
                "atas_nama"        : str(donasis.atas_nama),
                "bank"             : str(donasis.bank_tujuan_id),
                "rekening" : str(donasis.akad_donasi_rekening_id),
                "currency"        : str(donasis.mata_uang.name),
                "nominal"          : str(int(donasis.nominal)),
                "program_id"       : str(donasis.program_penyaluran_id.id),
                "program_name"     : programName,
                "tanggal_expired"   : str(self.dateTimezoneApply(donasis.tanggal_akhir_bayar)),
                "tanggal_bayar"  : str(self.dateTimezoneApply(donasis.tanggal_bayar)),
                "status": str(donasis.state)
        }

        pemberian.append(data);
        return Response(json.dumps(pemberian))

    @http.route('/pemberian_donasi_api_matahatimu', type='http', auth='public', methods=['POST'], csrf=False, website=True, content = 'noindex' , sitemap=False)
    def pemberian_donasi_api_matahatimu(self, **post):
        pemberian = []
        j = request.env['jam.class']
        source = post.get('source')
        email = post.get('email')        # mandatory
        nama = post.get('nama')          # mandatory
        telepon = post.get('telepon')    # mandatory
        atas_nama = post.get('atas_nama')
        mata_uang = post.get('mata_uang')# mandatory
        bank_id = post.get('bank_id')
        nominal = post.get('nominal')    # mandatory
        program_id = post.get('program_penyaluran')
        zakat_id = post.get('zakat_id')
        curr_user = request.env.user
        pembayaran = request.env['metoda.pembayaran'].sudo().search([('name','=','Virtual Account'),('active','=','1')])
        validity = int(pembayaran.transfer_validity);

        if not nama :
            return  Response(json.dumps({"status": "failed", "description": "Parameter 'nama' must be supplied"}))
        if not email :
            return  Response(json.dumps({"status": "failed", "description": "Parameter 'email' must be supplied"}))
        if not telepon :
            return  Response(json.dumps({"status": "failed", "description": "Parameter 'telepon' must be supplied"}))
        if not mata_uang :
            return  Response(json.dumps({"status": "failed", "description": "Parameter 'mata_uang' must be supplied"}))
        if not nominal :
            return  Response(json.dumps({"status": "failed", "description": "Parameter 'nominal' must be supplied"}))
        if not bank_id :
            return  Response(json.dumps({"status": "failed", "description": "Parameter 'bank' must be supplied"}))

        if not source :
            source = 'matahatimu';
        if not atas_nama :
            atas_nama = nama;

        # jam server
        jm = j.jam
        jam_svr = jm()
        tgl = datetime.datetime.strptime(jam_svr, "%Y-%B-%d %H:%M:%S")
        tanggal_akhir_bayar_web = tgl + datetime.timedelta(hours=validity)
        tanggal_akhir_bayar_sms = tanggal_akhir_bayar_web # tgl + datetime.timedelta(days=2)
        tanggal_akhir_bayar_sms = tanggal_akhir_bayar_sms.strftime('%d %b %Y')

        #jam database
        jam = tgl + datetime.timedelta(hours=-7)
        jam_end = jam + datetime.timedelta(hours=validity)

        donatur_vals = {
            'name': nama,
            'email': email,
            'mobile': telepon,
            'phone': telepon,
            'customer': True,
        }
        groups = request.env['res.groups'].sudo().search([('name','=','Public')])
        action = request.env['ir.actions.actions'].sudo().search([('name','=','Website Homepage')])
        donatur = request.env['res.partner'].sudo().search([('email','=',donatur_vals['email'])])
        nominal = int(str(nominal.replace(',','')))
        bank_name = request.env['res.bank'].sudo().search([('id','=',bank_id),('active','=','1')])
        currency = request.env['res.currency'].sudo().search([('name','ilike',mata_uang),('active','=','1')])
        program_name = ""
        min_nominal = 0
        campaign_email = ""
        if program_id :
            program_penyaluran = request.env['program.penyaluran'].sudo().search(
                [('id', '=', program_id), ('active', '=', '1')])
            program_name = program_penyaluran.name
            min_nominal = program_penyaluran.nominal_min

            campaign_emails = request.env['res.users'].sudo().search([('id','=',program_penyaluran.create_uid.id)])
            campaign_email = campaign_emails.email


            if min_nominal > 0:
                if nominal < min_nominal:
                    data = {
                        "code": 411,
                        "status": "Donasi lebih kecil dari minimal donasi."
                    }
                    pemberian.append(data);
                    return Response(json.dumps(pemberian))

            ad = request.env['akad.donasi'].sudo().search([('id','=',program_penyaluran.akad_donasi_id.id),('active','=','1')])
            adid = 4 # ad.id -- selalu crowd funding dari matahatimu.org
            adname = ad.name
            program_penyaluran_name = program_penyaluran.name
            if program_penyaluran.quota_id:
                program_quota = request.env['program.quota'].sudo().search([('id', '=', program_penyaluran.quota_id.id)])
                if program_quota.quota <= program_quota.quantity_donasi:
                    data = {
                        "code": 412,
                        "status": "Quota sudah habis."
                    }
                    pemberian.append(data);
                    return Response(json.dumps(pemberian))
        else:
            program_id = 0
            adid = 4
            adname = "Crowd Funding"
            program_penyaluran_name = ""

        pembayaran = request.env['metoda.pembayaran'].sudo().search([('name','=','Virtual Account'),('active','=','1')])
        program = request.env['program.penyaluran'].sudo().search([('id','=',program_id),('active','=','1')])
        nominal_min = int(program.nominal_min);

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
                        <p><a href='http://matahatimu.org/donasi' title='Donasi'>Back</a> \
                    </center> \
                </div>";

                return peringatan1


        donatur_eksisting = True
        if (len(donatur) == 0 ):
            donatur = request.env['res.partner'].sudo().create(donatur_vals)
            user_vals = {
                'name': nama,
                'login': email,
                'password': 'P4ssw0rd',
                'partner_id': donatur[0].id,
                'employee': False,
                'tz': 'Asia/Jakarta',
                'action_id': action[0].id,
            }
            users = request.env['res.users'].sudo().create(user_vals)

            url_register_users ="http://103.195.30.137:8070/register_users_api?nama="+nama+"&email="+email+"&phone="+telepon;
            status = requests.get(url_register_users).text
            

            donatur_eksisting = False

        bank_tujuan = bank_name.name +' ('+ bank_name.bic +')';
        va_bank_code = bank_name.bic_va;
        va_fee = bank_name.va_fee;
        banks_id = bank_name.id
        va_phone = donatur['no_virtual_account'];

        va = va_int = va_str = '';
        if va_bank_code and va_phone :
            va = va_bank_code + ' ' + va_phone;
            va_int = va_bank_code + va_phone;
            va_str = str(va_int)

        no_transaksi = request.env['ir.sequence'].sudo().next_by_code('ekoziska.donasi.seq') or ' '

        validity = pembayaran.transfer_validity;
        if adid == 4:
            nama_pemilik_rekening = "Matahatimu - " + nama
        else:
            nama_pemilik_rekening = "zisindosat - " + nama
        donasi_vals = {
            'no_transaksi' : no_transaksi,
            'donatur_id': donatur[0].id,
            'akad_donasi_id': adid,
            'metoda_pembayaran_id' : pembayaran.id,
            'nama' : nama,
            'atas_nama' : atas_nama,
            'bank_tujuan_id' : bank_tujuan,
            'nama_pemilik_rekening' : nama_pemilik_rekening,
            'akad_donasi_rekening_id' : va_int,
            'zakat_id' : zakat_id,
            'mata_uang' : currency.id,
            'nominal': nominal,
            'rate': rate,
            'idr_nominal': idr_nominal,
            'va_fee': va_fee,
            'program_penyaluran_id': int(str(program_id)),
            'validity' : validity,
            'telepon_donatur': telepon,
            'state' : 'confirm',
            'tanggal_akhir_bayar' : jam_end,
            'source' : source,
        }
        donasis = request.env['donasi'].sudo().create(donasi_vals)
        donasisrcv = request.env['donasi.receivable.virtual.account'].sudo().create(donasi_vals)
        if program_id:
            if program_penyaluran.quota_id:
                if program_quota:
                    if min_nominal:
                        value_quota = program_quota.quantity_donasi + divmod(idr_nominal, min_nominal)[0]
                    else:
                        value_quota = program_quota.quantity_donasi + 1
                    quota_val = {'quantity_donasi': value_quota}
                    program_quota.write(quota_val)

        email_donatur = donasis.email_donatur;

        # send SMS
        value = '{0:,}'.format(int(nominal))
        message = request.env['zisindosat.sms'].sudo().search([('name','=','donasi_matahatimu')])

        norek = str(donasis.akad_donasi_rekening_id)    
        akad_donasi_rekening_id_text = norek[0:4] + "." + norek[4:8] + "." + norek[8:12] + "." + norek[12:16];

        sms_message = message.sms + ' ' + str(currency.symbol) + ' ' + str(value) + ' ke ' + bank_tujuan + ' ' + akad_donasi_rekening_id_text + ' sebelum ' + str(tanggal_akhir_bayar_sms);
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
        mailing = request.env['mail.template'].sudo().search([('name','=','matahatimu')])
        test_emails = tools.email_split(email_donatur)
        bank_metodas = request.env['bank.metoda'].sudo().search([('bank_id','=',bank_name.id)])

        body_bank = []
        for row in bank_metodas :
            html_bank = "<br/><br/>"+ row.metoda_bayar +"<br/>"+row.diskripsi;
            body_bank.append(html_bank);

        body_pembayaran = body_bank[0] + body_bank[1] + body_bank[2];        
        body_html = "<div style='font-size:13px;font-family:&quot;Lucida Grande&quot;, Helvetica, Verdana, Arial, sans-serif;color: rgb(51, 55, 58); font-family: &quot;Open Sans&quot;, Arial, sans-serif; font-size: 18px; margin: 0px; padding: 0px;'> <span>"
        body_html+= donasis.donatur_id.name
        body_html+= ", terima kasih atas donasi Anda"
        if donasis.program_penyaluran_id:
            body_html+= " untuk campaign " + donasis.program_penyaluran_id.name

        body_html+= ".</span><br/><br/><span>Mohon segera transfer sebelum:</span><br/><span><b style='font-weight:bold;margin: 0px; padding: 0px;'> "
        body_html+= tanggal_akhir_bayar_sms +" </b></span><br/><br/> "
        body_html += "<blockquote style='border-style:none none none solid;padding:9px 18px 9px 18px;border-left-color:rgb(249, 249, 249);border-left-width:5px;font-size:16.25px;margin-bottom: 0px; margin-left: 40px; padding: 0px; border: 4px none rgb(246, 246, 246);'></blockquote> \
                        <b></b> \
                    </div> \
                    <h2 style='margin:18px 0 9px 0;font-size:20px;color:inherit;line-height:1.1;font-weight:bold;font-family: proxima-nova, HelveticaNeue-Light, &quot;Helvetica Neue Light&quot;, &quot;Helvetica Neue&quot;, Helvetica, Arial, &quot;Lucida Grande&quot;, sans-serif; line-height: 1.4; color: rgb(48, 55, 61); font-weight: 500; font-size: 30px; margin: 0px 0px 25px; padding: 0px;'> \
                        <b style='font-weight:bold;color: rgba(0, 0, 0, 0.87); font-family: &quot;Open Sans&quot;, Arial, sans-serif; margin: 0px; padding: 0px;'>Lakukan Transfer sebesar:</b> \
                        <br/> \
                        <span style='color: rgba(0, 0, 0, 0.87); font-family: &quot;Open Sans&quot;, Arial, sans-serif; margin: 0px; padding: 0px;'> \
                            <b style='font-weight:bold;margin: 0px; padding: 0px;'>"
        body_html+= currency.symbol+"."+value + " </b></span></h2> "
        body_html += "<div style='font-size:13px;font-family:&quot;Lucida Grande&quot;, Helvetica, Verdana, Arial, sans-serif;color: rgb(51, 55, 58); font-family: &quot;Open Sans&quot;, Arial, sans-serif; font-size: 18px; margin: 0px; padding: 0px;'> \
                        <span style='margin: 0px; padding: 0px;'>Ke:</span> \
                            <br/> \
                            <span> \
                                <b style='font-weight:bold;margin: 0px; padding: 0px;'> "
        body_html+= donasis.bank_tujuan_id +" </b></span><br/><span><b></b></span><span><b>No Rek. "
        body_html+= akad_donasi_rekening_id_text +" </b></span><br/><span><b style='font-weight:bold;margin: 0px; padding: 0px;'>Atas Nama "
        body_html+= donasis.nama_pemilik_rekening +"</b></span><br/></div>"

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

        partner_virtuals = request.env['res.partner.bank'].sudo().search([('sanitized_acc_number','=',va_str)])
        if not partner_virtuals :
            virtual_vals = {
                    'acc_number': va,
                    'currency_id': currency.id,
                    'display_name': atas_nama,
                    'bank_name': bank_name.name,
                    'bank_id': bank_name.id,
                    'bank_bic': bank_name.bic,
                    'acc_type': 'bank',
                    'partner_id': donatur[0].id,
                    'sanitized_acc_number': va,
                    'sequence': 1,
                    'active': 1,
                }

            virtuals = request.env['res.partner.bank'].sudo().create(virtual_vals)

        html_donasi = "<div style='text-align:center;margin-top:40px;'> \
                    <div class='row'> \
                        <div style='font-size:13px;font-family:&quot;Lucida Grande&quot;, Helvetica, Verdana, Arial, sans-serif;color: rgb(51, 55, 58); font-family: &quot;Open Sans&quot;, Arial, sans-serif; font-size: 18px; margin: 0px; padding: 0px;'> \
                            <span>"+ donasis.donatur_id.name +", terima kasih atas donasi Anda"
        if donasis.program_penyaluran_id:
            html_donasi+= " untuk campaign "+ donasis.program_penyaluran_id.name

        html_donasi+= ".</span> \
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
                                <span><b>No Rek. "+ akad_donasi_rekening_id_text +" </b></span> \
                                <br/> \
                                <span> \
                                    <b style='font-weight:bold;margin: 0px; padding: 0px;'>Atas Nama "+ donasis.nama_pemilik_rekening +" </b> \
                                </span> \
                                <br/> \
                        </div> \
                        </br> \
                        <div> \
                            <center> \
                                <a href='http://matahatimu.org/' title='Donasi' style='padding:10px 20px;background-color:#f0ba30;border-radius:10px;color:white;text-decoration:none;'>OK</a> \
                            </center> \
                        </div> \
                    </div> \
                    </div> \
                    ";

        # return html_donasi
        # return http.local_redirect('https://matahatimu.org/' )

        # return http.local_redirect('http://localhost:8070/donasi_selesai', [('nama', nama),
        return http.local_redirect('https://matahatimu.org/donasi_selesai', [('nama', nama),
                                                                                  ('akad_donasi_id', adname),
                                                                                  ('bank_tujuan', bank_tujuan),
                                                                                  ('banks_id', banks_id),
                                                                                  ('akad_donasi_rekening_id_text', akad_donasi_rekening_id_text),
                                                                                  ('nominal', nominal),
                                                                                  ('mata_uang', mata_uang),
                                                                                  ('metoda_pembayaran', pembayaran),
                                                                                  # ('qr', qr),
                                                                                  ])

    @http.route('/donasi_api_matahatimu', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def donasi_api_matahatimu_view(self, **post):
        j = request.env['jam.class']
        curr_user = request.env.user;
        login = post.get('login')
        token = post.get('token')

        donasi = []
        if token == 'qsadsad9ewe434534' :
            if not login:
                login = "%"
                login_sign = "like"
            else:
                login_sign = "="

            status = post.get('status')
            if not status:
                status = "%"
                status_sign = "like"
            else:
                status_sign = "="

            if post.get('akad_donasi'):
                akad_donasi = int(post.get('akad_donasi'))
                akad_donasi_sign = "="
            else:
                akad_donasi = "%"
                akad_donasi_sign = "like"

            program_id = post.get('program')
            if not program_id:
                donasis = request.env['donasi'].sudo().search([('email_donatur', login_sign, login),
                                                               ('state', status_sign, status),
                                                               ('akad_donasi_id', akad_donasi_sign, akad_donasi)
                                                               ], order='tanggal desc')
            else:
                program_id = int(program_id)
                program_sign = "="
                donasis = request.env['donasi'].sudo().search([('email_donatur', login_sign, login),
                                                               ('state', status_sign, status),
                                                               ('program_penyaluran_id', program_sign, program_id),
                                                               ('akad_donasi_id', akad_donasi_sign, akad_donasi)
                                                               ], order = 'tanggal desc')

            donasi = []
            for don in donasis:
                programName = ''
                if don.program_penyaluran_id:
                    programName = str(don.program_penyaluran_id.name)
                else:
                    if don.akad_donasi_id == 1:
                        if don.zakat_id:
                            programName = str(don.zakat_id.name)
                        else:
                            programName = str(don.akad_donasi_id.name)
                    else:
                        programName = str(don.akad_donasi_id.name)
                data = {
                        "no_transaksi"     : str(don.no_transaksi),
                        "tanggal"          : str(self.dateTimezoneApply(don.tanggal)),
                        # "donatur"       : str(don.donatur_id.name),
                        "akad_donasi"   : str(don.akad_donasi_id.name),
                        # "email" : str(don.email_donatur),
                        # "telepon"  : str(don.telepon_donatur),
                        # "nama"             : str(don.nama),
                        "atas_nama"        : str(don.atas_nama),

                        "bank"             : str(don.bank_tujuan_id),
                        "rekening" : str(don.akad_donasi_rekening_id),
                        "currency"        : str(don.mata_uang.name),
                        "nominal"          : str(int(don.nominal)),
                        "program_id"       : str(don.program_penyaluran_id.id),
                        "program_name"     : programName,
                        "tanggal_expired"   : str(self.dateTimezoneApply(don.tanggal_akhir_bayar)),
                        "tanggal_bayar"  : str(self.dateTimezoneApply(don.tanggal_bayar)),
                        "status": str(don.state)
                }

                donasi.append(data)
        return Response(json.dumps(donasi))


    @http.route('/penyaluran_dana_api_matahatimu', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def penyaluran_dana_matahatimu_view(self, **get):
        j = request.env['jam.class']
        curr_user = request.env.user;

        program_id = get.get('program')
        if not program_id:
            program_id = "%"
            program_sign = "like"
        else:
            program_id = int(program_id)
            program_sign = "="

        penyalurans = request.env['transaksi.penyaluran'].sudo().search([('program_penyaluran_id', program_sign, program_id),('active', '=', True)], order = 'create_date desc')
        penyaluran = []
        for pen in penyalurans:
            data = {
                    "currency"        : str(pen.mata_uang.name),
                    "nominal"          : str(int(pen.nominal)),
                    "program_id"       : str(pen.program_penyaluran_id.id),
                    "program_name"       : str(pen.program_penyaluran_id.name),
                    "create_date"       : str(self.dateTimezoneApply(pen.create_date)),
            }

            penyaluran.append(data)
        return Response(json.dumps(penyaluran))

    @http.route('/bank_tujuan_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def bank_tujuan_api_view(self, **get):
        # /bank_tujuan_api?metoda_id=2&akad_nm=Zakat&token=pkoioie033433
        token = get.get('token')
        metoda_id = int(get.get('metoda_id'))
        akad_nm = str(get.get('akad_nm'))

        metoda = []
        if metoda_id and token == 'pkoioie033433' :
            metodas = request.env['metoda.pembayaran'].sudo().search([('id', '=', metoda_id),('active', '=', True)])
            data = {}
            for met in metodas.metoda_ids:
                if met.metoda_id.name ==  'Transfer Bank':
                    if str(met.akad_donasi_id.name) == akad_nm :
                        data = {
                                "id"       : str(met.id),
                                "name"     : str(met.name),
                                "metoda_nm"       : str(met.metoda_id.name),
                                "akad_donasi_nm"       : str(met.akad_donasi_id.name),
                            }
                        if data :        
                            metoda.append(data)

                else :
                    data = {
                            "id"       : str(met.id),
                            "name"     : str(met.name),
                            "metoda_nm"       : str(met.metoda_id.name),
                            "akad_donasi_nm"       : str(met.akad_donasi_id.name),
                        }
                    if data :        
                        metoda.append(data)

        return Response(json.dumps(metoda))


    @http.route('/iuran_api_iuranmu', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def iuran_api_iuranmu_view(self, **post):
        # /iuran_api_iuranmu?login=081296512614&token=qsadsad9ewe434534
        login = post.get('login')
        token = post.get('token')
        iuran = []
        if token == 'qsadsad9ewe434534' :
            iurans = request.env['donasi'].sudo().search([('email_donatur','ilike',login),('akad_donasi_id.id','=',5)])
            for don in iurans:
                data = {
                        "no_transaksi"     : str(don.no_transaksi),
                        "tanggal"          : str(self.dateTimezoneApply(don.tanggal)),
                        # "donatur"       : str(don.donatur_id.name),
                        "akad_donasi"   : str(don.akad_donasi_id.name),
                        "email" : str(don.email_donatur),
                        # "telepon"  : str(don.telepon_donatur),
                        # "nama"             : str(don.nama),
                        "atas_nama"        : str(don.atas_nama),

                        "bank"             : str(don.bank_tujuan_id),
                        "rekening" : str(don.akad_donasi_rekening_id),
                        "currency"        : str(don.mata_uang.name),
                        "nominal"          : str(int(don.nominal)),
                        "program_id"       : str(don.program_penyaluran_id.id),
                        # "program_name"     : programName,
                        "tanggal_expired"   : str(self.dateTimezoneApply(don.tanggal_akhir_bayar)),
                        "tanggal_bayar"  : str(self.dateTimezoneApply(don.tanggal_bayar)),
                        "status": str(don.state)
                }

                iuran.append(data)
        return Response(json.dumps(iuran))

    # @http.route('/uniquenumber_api', type='http', auth='public', website=True)
    # def metoda_iuran_api_view(self, **get):
    #     token = get.get('token')
    #
    #     unique = []
    #     if token == 'pkoioie033433' :
    #         digit_rek = request.env['ir.sequence'].sudo().next_by_code('ekoziska.transfer.seq') or ' '
    #         data = {
    #             "uniq": digit_rek,
    #         }
    #         unique.append(data)
    #
    #     return Response(json.dumps(unique))
