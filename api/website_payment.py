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
        now_utc = datetime.datetime.now(timezone('UTC'))
        now_jakarta = now_utc.astimezone(timezone('Asia/Jakarta'))
        return now_jakarta.strftime(fmt)


class Website_Payment (http.Controller):
    @http.route('/payment_api', type='http', auth='public', methods=['GET'], csrf=False, website=True, content = 'noindex' , sitemap=False)
    def payment_api(self, **get):
        j = request.env['jam.class']
        rekening = get.get('rekening')          # mandatory
        nominal = get.get('nominal')    # mandatory
        token = get.get('token')

        payment = []
        if token == 'qwertyuiop123456789' :
            # jam server
            jm = j.jam
            jam_svr = jm()
            tgl = datetime.datetime.strptime(jam_svr, "%Y-%B-%d %H:%M:%S")
            jam = tgl + datetime.timedelta(hours=-7)
            # donasis_rcv = request.env['donasi.receivable.virtual.account'].sudo().search([('akad_donasi_rekening_id','=',rekening),('nominal','=',nominal)],limit=1)
            donasis_rcv = request.env['donasi.receivable.virtual.account'].sudo().search([('akad_donasi_rekening_id','=',rekening)],limit=1)
            donasis = request.env['donasi'].sudo().search([('no_transaksi','=',donasis_rcv.no_transaksi)])
            rate = 1
            if donasis.rate :
                rate = float(donasis.rate)

            idr_nominal = float(nominal) * rate;

            donasi_vals = {
                'tanggal_bayar' : jam,
                'nominal' : nominal,
                'idr_nominal' : idr_nominal,
                'state' : 'paid',
            }

            hasil = 'false';
            telepon_donatur = '';
            email_donatur = '';
            if donasis :
                hasil = 'true';
                donasi_write = donasis.write(donasi_vals);
                telepon_donatur = donasis.telepon_donatur;
                email_donatur = donasis.email_donatur;

                 # send SMS
                # if donasis.program_penyaluran_id.name in  'Malam Amal Maher Zain, dkk' :
                #     message = request.env['zisindosat.sms'].sudo().search([('name','=','received_maher_180319')])
                # else :
                if donasis.akad_donasi_id.name == "Crowd Funding":
                    message = request.env['zisindosat.sms'].sudo().search([('name','=','receive_donasi_matahatimu')])
                else:
                    message = request.env['zisindosat.sms'].sudo().search([('name','=','receive_donasi')])

                sms_message = message.sms ;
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
                if donasis.akad_donasi_id.name == "Crowd Funding":
                    mailing = request.env['mail.template'].sudo().search([('name', '=', 'receive_donasi_matahatimu')])
                else:
                    mailing = request.env['mail.template'].sudo().search([('name', '=', 'receive_donasi')])

                test_emails = tools.email_split(email_donatur)

                body_html = "<div><h3>Assalamu'alaikum "+ donasis.donatur_id.name +",</h3></div> \
                            <br/> \
                            <div><p>Terimakasih, transfer " + donasis.akad_donasi_id.name + " anda"
                if donasis.program_penyaluran_id:
                    body_html += " untuk program " + donasis.program_penyaluran_id.name +" telah kami terima."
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

                    mail = request.env['mail.mail'].create(mail_values)
                    mails |= mail
                mails.send()
    
                donasis_rcv.unlink()
        
            data = {
                "rekening" : str(rekening),
                "nominal" : str(nominal),
                "hasil" : str(hasil),
            }

        else :
            data = {
                "token" : 'false',
            }

        # /payment_api?rekening=8903902500000042&nominal=15&token=qwertyuiop123456789
        payment.append(data);
        return Response(json.dumps(payment))

    @http.route('/payment_api_post', type='http', auth='public', methods=['POST'], csrf=False, website=True, content = 'noindex' , sitemap=False)
    def payment_api_post(self, **post):
        j = request.env['jam.class']
        rekening = post.get('rekening')          # mandatory
        nominal = post.get('nominal')    # mandatory
        token = post.get('token')

        payment = []
        if token == 'qwertyuiop123456789' :
            # jam server
            jm = j.jam
            jam_svr = jm()
            tgl = datetime.datetime.strptime(jam_svr, "%Y-%B-%d %H:%M:%S")
            jam = tgl + datetime.timedelta(hours=-7)
            # donasis_rcv = request.env['donasi.receivable.virtual.account'].sudo().search([('akad_donasi_rekening_id','=',rekening),('nominal','=',nominal)],limit=1)
            donasis_rcv = request.env['donasi.receivable.virtual.account'].sudo().search([('akad_donasi_rekening_id','=',rekening)],limit=1)
            donasis = request.env['donasi'].sudo().search([('no_transaksi','=',donasis_rcv.no_transaksi)])
            rate = 1
            if donasis.rate :
                rate = float(donasis.rate)

            idr_nominal = float(nominal) * rate;

            donasi_vals = {
                'tanggal_bayar' : jam,
                'nominal' : nominal,
                'idr_nominal' : idr_nominal,
                'state' : 'paid',
            }

            hasil = 'false';
            telepon_donatur = '';
            email_donatur = '';
            if donasis :
                hasil = 'true';
                donasi_write = donasis.write(donasi_vals);
                telepon_donatur = donasis.telepon_donatur;
                email_donatur = donasis.email_donatur;

                 # send SMS
                if donasis.akad_donasi_id.name == "Crowd Funding":
                    message = request.env['zisindosat.sms'].sudo().search([('name','=','receive_donasi_matahatimu')])
                else:
                    message = request.env['zisindosat.sms'].sudo().search([('name','=','receive_donasi')])
                    
                sms_message = message.sms ;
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
                if donasis.akad_donasi_id.name == "Crowd Funding":
                    mailing = request.env['mail.template'].sudo().search([('name', '=', 'receive_donasi_matahatimu')])
                else:
                    mailing = request.env['mail.template'].sudo().search([('name', '=', 'receive_donasi')])

                test_emails = tools.email_split(email_donatur)

                body_html = "<div><h3>Assalamu'alaikum "+ donasis.donatur_id.name +",</h3></div> \
                            <br/> \
                            <div><p>Terimakasih, transfer " + donasis.akad_donasi_id.name + " anda"
                if donasis.program_penyaluran_id:
                    body_html += " untuk program " + donasis.program_penyaluran_id.name +" telah kami terima."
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

                    mail = request.env['mail.mail'].create(mail_values)
                    mails |= mail
                mails.send()
    
                donasis_rcv.unlink()
        
            data = {
                "rekening" : str(rekening),
                "nominal" : str(nominal),
                "hasil" : str(hasil),
            }

        else :
            data = {
                "token" : 'false',
            }

        # /payment_api?rekening=8903902500000042&nominal=15&token=qwertyuiop123456789
        payment.append(data);
        return Response(json.dumps(payment))
