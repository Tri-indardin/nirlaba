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
from bs4 import BeautifulSoup


class Website_anggota_api (http.Controller):
    @http.route('/iuran/telepon_api', type='http', auth='public', website=True, cors='*', content = 'noindex' , sitemap=False)
    def telepon_api_view(self, **get):
        # /iuran/telepon_api?telepon=081296512614&token=sddsad3e3efrtrrtr
        token = get.get('token')
        ktelepon = get.get('telepon')
        tel = []
        if ktelepon and token == 'sddsad3e3efrtrrtr' :
            telepons = request.env['member.register'].sudo().search([('telepon', '=', ktelepon)], limit=1)
            for pen in telepons:
                func = request.env['member.function'].sudo().search([('name', '=', pen.function.name)])
                typ = request.env['member.type'].sudo().search([('name', '=', pen.tipe.name)])
                data = {
                        "name"       : str(pen.name),
                        "gender"     : str(pen.jenis_kelamin),
                        "email"      : str(pen.email),
                        "telepon"    : str(pen.telepon),
                        "kam"        : str(pen.kam),
                        "function"   : str(pen.function.name),
                        "tipe"       : str(pen.tipe.name),
                        "function_id"   : str(pen.function.id),
                        "tipe_id"       : str(pen.tipe.id),
                        "wilayah"    : str(pen.wilayah.id),
                        "wilayah_nm" : str(pen.wilayah.name),
                        "daerah"     : str(pen.daerah.id),
                        "daerah_nm"  : str(pen.daerah.name),
                        "cabang"     : str(pen.cabang),
                        "rating"     : str(pen.rating),
                        "wajib"      : str(func.value_iuran),
                        "infaq"      : str(typ.value_infaq),
                }

                tel.append(data)
        return Response(json.dumps(tel))

    @http.route('/iuran/anggota_api', type='http', auth='public', website=True, cors='*', content = 'noindex' , sitemap=False)
    def anggota_api_view(self, **get):
        # /iuran/anggota_api?kam=212&token=eferewr32432dfdsfdsfs321321
        token = get.get('token')
        ktam = get.get('kam')
        kam = []
        if ktam and token == 'eferewr32432dfdsfdsfs321321' :
            kams = request.env['member.register'].sudo().search([('kam', '=', ktam)])
            for pen in kams:
                func = request.env['member.function'].sudo().search([('name', '=', pen.function.name)])
                typ = request.env['member.type'].sudo().search([('name', '=', pen.tipe.name)])
                data = {
                        "name"       : str(pen.name),
                        "email"      : str(pen.email),
                        "telepon"    : str(pen.telepon),
                        "function"   : str(pen.function.name),
                        "tipe"       : str(pen.tipe.name),
                        "function_id"   : str(pen.function.id),
                        "tipe_id"       : str(pen.tipe.id),
                        "wilayah"    : str(pen.wilayah.id),
                        "wilayah_nm" : str(pen.wilayah.name),
                        "daerah"     : str(pen.daerah.id),
                        "daerah_nm"     : str(pen.daerah.name),
                        "cabang"     : str(pen.cabang),
                        "rating"     : str(pen.rating),
                        "wajib"     : str(func.value_iuran),
                        "infaq"     : str(typ.value_infaq),
                }

                kam.append(data)
        return Response(json.dumps(kam))


    @http.route('/iuran/wilayah_ktam_api', type='http', auth='public', website=True, cors='*', content = 'noindex' , sitemap=False)
    def wilayah_ktam_api_view(self, **get):
        # /iuran/wilayah_ktam_api?kam=0905&token=eferewr32432dfdsfdsfs321321
        token = get.get('token')
        ktam = get.get('kam')

        wilayah_id = int(str(ktam[0:2]))
        # print ('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_wilayah_id',wilayah_id)
        wilayah = []
        if wilayah_id and token == 'eferewr32432dfdsfdsfs321321' :
            wilayahs = request.env['wilayah'].sudo().search([('kode', '=', wilayah_id),('active', '=', True)])
            for pen in wilayahs:
                data = {
                        "id"       : str(pen.id),
                        "kode"       : str(pen.kode),
                        "name"       : str(pen.name),
                }

                wilayah.append(data)
        return Response(json.dumps(wilayah))

    @http.route('/iuran/daerah_ktam_api', type='http', auth='public', website=True, cors='*', content = 'noindex' , sitemap=False)
    def daerah_ktam_api_view(self, **get):
        # /iuran/daerah_ktam_api?kam=0905&token=eferewr32432dfdsfdsfs321321
        token = get.get('token')
        ktam = get.get('kam')
        daerah_id = int(str(ktam[0:4]))
        # print ('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_daerah_id',daerah_id)
        daerah = []
        if daerah_id and token == 'eferewr32432dfdsfdsfs321321' :
            daerahs = request.env['daerah'].sudo().search([('kode', '=', daerah_id),('active', '=', True)])
            for pen in daerahs:
                data = {
                        "wilayah"    : str(pen.wilayah.name),
                        "id"         : str(pen.id),
                        "kode"       : str(pen.kode),
                        "name"       : str(pen.name),
                }

                daerah.append(data)
        return Response(json.dumps(daerah))

    @http.route('/iuran/ranting_api', type='http', auth='public', website=True, cors='*', content = 'noindex' , sitemap=False)
    def ranting_iuran_api_view(self, **get):

        # /iuran/daerah_api?wilayah_id=9&token=eferewr32432dfdsfdsfs321321
        token = get.get('token')
        wilayah_id = int(get.get('wilayah_id'))
        if get.get('daerah_id'):
            daerah_id = int(get.get('daerah_id'))
        else:
            daerah_id = get.get('daerah_id')

        cabang_name = get.get('cabang_nm')
        ranting_name = get.get('ranting_nm')
        ranting = []
        if wilayah_id and daerah_id and cabang_name and token == 'eferewr32432dfdsfdsfs321321' :
            rantings = request.env['member.register'].sudo().search([('wilayah', '=', wilayah_id),('daerah', '=', daerah_id),('cabang', '=', cabang_name),('rating', 'ilike', ranting_name)], order="rating")
            for pen in rantings:
                data = {
                        "ranting"    : str(pen.rating),
                }
                ranting.append(data)
        return Response(json.dumps(ranting))

    @http.route('/iuran/cabang_api', type='http', auth='public', website=True, cors='*', content = 'noindex' , sitemap=False)
    def cabang_iuran_api_view(self, **get):

        # /iuran/daerah_api?wilayah_id=9&token=eferewr32432dfdsfdsfs321321
        token = get.get('token')
        wilayah_id = int(get.get('wilayah_id'))
        if get.get('daerah_id'):
            daerah_id = int(get.get('daerah_id'))
        else:
            daerah_id = get.get('daerah_id')

        cabang_name = get.get('cabang_nm')
        cabang = []
        if wilayah_id and daerah_id and token == 'eferewr32432dfdsfdsfs321321' :
            cabangs = request.env['member.register'].sudo().search([('wilayah', '=', wilayah_id),('daerah', '=', daerah_id),('cabang', 'ilike', cabang_name)], order="cabang")
            for pen in cabangs:
                data = {
                        "cabang"    : str(pen.cabang),
                }
                cabang.append(data)
        return Response(json.dumps(cabang))

    @http.route('/iuran/daerah_api', type='http', auth='public', website=True, cors='*', content = 'noindex' , sitemap=False)
    def daerah_iuran_api_view(self, **get):
        # /iuran/daerah_api?wilayah_id=9&token=eferewr32432dfdsfdsfs321321
        token = get.get('token')
        wilayah_id = get.get('wilayah_id')
        daerah_name = get.get('daerah_nm')
        daerah = []
        if wilayah_id and token == 'eferewr32432dfdsfdsfs321321' :
            daerahs = request.env['daerah'].sudo().search([('wilayah.id', '=', wilayah_id),('name', 'ilike', daerah_name),('active', '=', True)])
            for pen in daerahs:
                data = {
                        "wilayah"    : str(pen.wilayah.name),
                        "id"         : str(pen.id),
                        "kode"       : str(pen.kode),
                        "name"       : str(pen.name),
                }

                daerah.append(data)
        return Response(json.dumps(daerah))

    @http.route('/iuran/wilayah_api', type='http', auth='public', website=True, cors='*', content = 'noindex' , sitemap=False)
    def wilayah_iuran_api_view(self, **get):
        # /iuran/wilayah_api?token=eferewr32432dfdsfdsfs321321
        token = get.get('token')
        wilayah = []
        if token == 'eferewr32432dfdsfdsfs321321' :
            wilayahs = request.env['wilayah'].sudo().search([('active', '=', True)])
            for pen in wilayahs:
                data = {
                        "kode"       : str(pen.kode),
                        "name"       : str(pen.name),
                }

                wilayah.append(data)
        return Response(json.dumps(wilayah))

    @http.route('/iuran/posisi_api', type='http', auth='public', website=True, cors='*', content = 'noindex' , sitemap=False)
    def posisi_iuran_api_view(self, **get):
        # /iuran/posisi_api?token=eferewr32432dfdsfdsfs321321
        token = get.get('token')
        posisi = []
        if token == 'eferewr32432dfdsfdsfs321321' :
            posisis = request.env['member.function'].sudo().search([('active', '=', True)])
            for pos in posisis:
                data = {
                        "id"       : str(pos.id),
                        "name"       : str(pos.name),
                        "value"       : str(pos.value_iuran),
                }

                posisi.append(data)
        return Response(json.dumps(posisi))

    @http.route('/iuran/tipe_api', type='http', auth='public', website=True, cors='*', content = 'noindex' , sitemap=False)
    def tipe_iuran_api_view(self, **get):
        # /iuran/tipe_api?token=eferewr32432dfdsfdsfs321321
        token = get.get('token')
        tipe = []
        if token == 'eferewr32432dfdsfdsfs321321' :
            tipes = request.env['member.type'].sudo().search([('active', '=', True)])
            for tip in tipes:
                data = {
                        "id"       : str(tip.id),
                        "name"       : str(tip.name),
                        "value"       : str(tip.value_infaq),
                }

                tipe.append(data)
        return Response(json.dumps(tipe))

    @http.route('/iuran/pangkal_api', type='http', auth='public', website=True, cors='*', content = 'noindex' , sitemap=False)
    def pangkal_iuran_api_view(self, **get):
        # /iuran/pangkal_api?token=eferewr32432dfdsfdsfs321321
        token = get.get('token')
        pangkal = []
        if token == 'eferewr32432dfdsfdsfs321321' :
            pangkals = request.env['member.pangkal'].sudo().search([('active', '=', True)])
            for pang in pangkals:
                data = {
                        "name"       : str(pang.name),
                        "value"       : str(pang.value_pangkal),
                }

                pangkal.append(data)
        return Response(json.dumps(pangkal))


    @http.route('/iuran/period_api', type='http', auth='public', website=True, cors='*', content = 'noindex' , sitemap=False)
    def period_iuran_api_view(self, **get):
        # /iuran/period_api?token=eferewr32432dfdsfdsfs321321
        token = get.get('token')
        period = []
        if token == 'eferewr32432dfdsfdsfs321321' :
            periods = request.env['iuran.period'].sudo().search([], order="periodId asc")
            for per in periods:
                data = {
                        "name"       : str(per.name),
                        "periodId"   : str(per.periodId),
                        "id"         : str(per.id),
                }

                period.append(data)
        return Response(json.dumps(period))


    @http.route('/iuran/bank_tujuan_api', type='http', auth='public', website=True, cors='*', content = 'noindex' , sitemap=False)
    def metoda_iuran_api_view(self, **get):
        # /iuran/bank_tujuan_api?metoda_id=2&akad_nm=Zakat&token=pkoioie033433
        token = get.get('token')

        metoda_id = ""
        metoda = get.get('metoda_id')
        if metoda != "undefined" :
            metoda_id = int(metoda)

        akad_nm = str(get.get('akad_nm'))

        metoda = []
        if metoda_id and token == 'pkoioie033433' :
            metodas = request.env['metoda.pembayaran'].sudo().search([('id', '=', metoda_id),('active', '=', True)])
            data = {}
            for met in metodas.metoda_ids:
                if metoda_id ==  2:
                    if str(met.akad_donasi_id.name) == akad_nm :
                        data = {
                                "id"       : str(met.id),
                                "name"     : str(met.name),
                                # "metoda_nm"       : str(met.metoda_id.name),
                                # "akad_donasi_nm"       : str(met.akad_donasi_id.name),
                            }
                        if data :        
                            metoda.append(data)

                else :
                    data = {
                            "id"       : str(met.id),
                            "name"     : str(met.name),
                            # "metoda_nm"       : str(met.metoda_id.name),
                            # "akad_donasi_nm"       : str(met.akad_donasi_id.name),
                        }
                    if data :        
                        metoda.append(data)

        return Response(json.dumps(metoda))

    @http.route('/iuran/metoda_pembayaran_api', type='http', auth='public', website=True, cors='*', content = 'noindex' , sitemap=False)
    def metoda_pembayaran_api_view(self, **get):
        # /iuran/metoda_pembayaran_api?token=pkoioie033433
        token = get.get('token')
        metoda = []
        if token == 'pkoioie033433' :
            metodas = request.env['metoda.pembayaran'].sudo().search([('active', '=', True),('penerima_bank','=',True)])
            for met in metodas :
                data = {
                            "id"                : str(met.id),
                            "name"              : str(met.name),
                            "penerima_bank"     : met.penerima_bank,
                            "transfer_validity" : str(met.transfer_validity),
                            "jemput_donasi"     : met.jemput_donasi,
                            "default"           : met.default,
                        }
                metoda.append(data)

        return Response(json.dumps(metoda))


    @http.route('/iuran/akad_donasi_api', type='http', auth='public', website=True, cors='*', content = 'noindex' , sitemap=False)
    def akad_donasi_api_view(self, **get):
        # /iuran/akad_donasi_api?token=eferewr32432dfdsfdsfs321321
        token = get.get('token')
        wilayah = []
        if token == 'eferewr32432dfdsfdsfs321321' :
            wilayahs = request.env['akad.donasi'].sudo().search([('active', '=', True)])
            for pen in wilayahs:
                data = {
                        "id"       : str(pen.id),
                        "name"       : str(pen.name),
                }

                wilayah.append(data)
        return Response(json.dumps(wilayah))


    @http.route('/iuran/bayar_api', type='http', auth='public', csrf=False, website=True, cors='*', content = 'noindex' , sitemap=False)
    def bayar_iuran_api(self, **get):
        # /iuran/bayar_api?nama=Fulan&email=indard3@yahoo.com&telepon=081296512614&kam=0905081111102033&posisi=1&tipe=3&wilayah=9&daerah=137&cabang=Kebun Jeruk&rating=cipinang&nominal=45000&mata_uang=13&metoda_pembayaran=3&jml_bulan=1&awal_periode_bayar=1901&bank_tujuan=436&token=pkoioie033433
        j = request.env['jam.class']

        nama = get.get('nama')
        email = get.get('email')
        telepon = get.get('telepon')
        kam = get.get('kam')
        function = get.get('posisi')
        tipe = get.get('tipe')
        wilayah = get.get('wilayah')
        daerah = get.get('daerah')
        cabang = get.get('cabang')
        rating = get.get('rating')
        nominal = get.get('nominal')

        mata_uang = get.get('mata_uang')
        metoda_pembayaran = get.get('metoda_pembayaran')
        jml_bulan = get.get('jml_bulan') 
        awal_periode_id = get.get('awal_periode_id')
        bank_tujuan = get.get('bank_tujuan')
        validity = get.get('validity')

        # print('xxxxxxxxxxxxx',nama,email,telepon,kam,function,tipe,wilayah,daerah,cabang,rating,nominal,mata_uang,metoda_pembayaran,jml_bulan,awal_periode_bayar,bank_tujuan)

        akad_donasis = request.env['akad.donasi'].sudo().search([('active','=','1'),('name','ilike','Iuran')],limit=1)
        akad_donasi_id = akad_donasis.id

        if not email :
            email = telepon

        members = request.env['member.pangkal'].sudo().search([('active', '=', True)],limit=1)
        pam = members.value_pangkal
        pam_id = members.id

        posisis = request.env['member.function'].sudo().search([('active', '=', True),('id', '=', function)],limit=1)
        iwa = posisis.value_iuran

        tipes = request.env['member.type'].sudo().search([('active', '=', True),('id', '=', tipe)],limit=1)
        ifa = tipes.value_infaq

        donatur = request.env['res.partner'].sudo().search([('email','=',email)], limit=1)
        pembayaran = request.env['metoda.pembayaran'].sudo().search([('id','=',metoda_pembayaran),('active','=','1')])

        bayar = []
        token = get.get('token')
        if token == 'pkoioie033433' :
            if not donatur :
                no_virtual_account =''
                if pembayaran.name == "Virtual Account" :
                    no_virtual_account = request.env['ir.sequence'].sudo().next_by_code('ekoziska.va.seq') or ' '
                
                donatur_vals = {
                    'name': nama,
                    'email': email,
                    'mobile': telepon,
                    'phone': telepon,
                    'customer': True,
                    'no_virtual_account': no_virtual_account,
                }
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
                        'sale_team_id' : '',
                    }
                users = request.env['res.users'].sudo().create(user_vals)

            donatur_id = donatur.id

            members = request.env['member.register'].sudo().search([('kam','=',kam)], limit=1)
            if members :
                member_id = members
            else :
                member_vals = {
                    'name': nama,
                    'email': email,
                    'telepon': telepon,
                    'kam': kam,
                    'function': function,
                    'tipe': tipe,
                    'wilayah': wilayah,
                    'daerah': daerah,
                    'cabang': cabang,
                    'rating': rating,
                    'uang_pangkal': 1,
                    'active': 1,
                }

                create_members = request.env['member.register'].sudo().create(member_vals)
                member_id = create_members


            
            currencies = request.env['res.currency'].sudo().search([('id','=',mata_uang)])
            currencies_name = currencies.name

            banks = request.env['res.bank'].sudo().search([('id','=',bank_tujuan),('active','=','1'),('metoda_id.id','=',pembayaran.id)])
            bic_va = banks.bic_va
            banks_id = banks.id
            if banks.bic :
                bank_tujuan = banks.name +' ('+ banks.bic +')';
            if banks.bic_va :        
                va_bank_code = banks.bic_va;
            
            va_phone = donatur['no_virtual_account']; #telepon;
            va = va_int = va_str = '';

            if pembayaran.name == "Virtual Account" :
                if va_bank_code and va_phone :
                    va = va_bank_code + ' ' + va_phone;
                    va_int = va_bank_code + va_phone;
                    va_str = str(va_int)
            else :
                va_int = banks.rekening

            no_transaksi = request.env['ir.sequence'].sudo().next_by_code('ekoziska.donasi.seq') or ' '
            if nominal :
                iuran_vals = {
                        'no_transaksi' : no_transaksi,
                        'donatur_id': donatur_id,
                        'akad_donasi_id': akad_donasi_id,
                        'metoda_pembayaran_id' : metoda_pembayaran,
                        'nama' : nama,
                        'bank_tujuan_id' : bank_tujuan,
                        'mata_uang' : mata_uang,
                        'nominal': nominal,
                        'source': 'zisindosat',
                        'program_penyaluran_id': pam_id,
                        'validity' : validity,
                        'telepon_donatur': telepon,
                        'akad_donasi_rekening_id' : va_int,
                        'state' : 'confirm',
                    }
                donasis = request.env['donasi'].sudo().create(iuran_vals)
                donasisrcv = request.env['donasi.receivable.virtual.account'].sudo().create(iuran_vals)

                validity = int(donasis.metoda_pembayaran_id.transfer_validity);
                telepon_donatur = donasis.telepon_donatur;
                email_donatur = email;

                jm = j.jam
                jam = jm()
                tgl = datetime.datetime.strptime(jam, "%Y-%B-%d %H:%M:%S")
                tanggal_akhir_bayar_web = tgl + datetime.timedelta(hours=validity)

                tanggal_akhir_bayar_sms = tanggal_akhir_bayar_web # tgl + datetime.timedelta(days=2)
                tanggal_akhir_bayar_sms = tanggal_akhir_bayar_sms.strftime('%d %b %Y')

                # send SMS
                value = '{0:,}'.format(int(donasis.nominal))
                message = request.env['zisindosat.sms'].sudo().search([('name','=','iuran')])
                
                norek = str(donasis.akad_donasi_rekening_id)    
                akad_donasi_rekening_id_text = norek[0:4] + "." + norek[4:8] + "." + norek[8:12] + "." + norek[12:16];

                sms_message = message.sms + ' ' + str(donasis.mata_uang.symbol) + ' ' + str(value) + ' ke ' + donasis.bank_tujuan_id + ' ' + akad_donasi_rekening_id_text + ' sebelum ' + str(tanggal_akhir_bayar_sms);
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
                mailing = request.env['mail.template'].sudo().search([('name','=','iuran')])
                test_emails = tools.email_split(email_donatur)

            
            
            iuran_head = {
                        'no_transaksi' : no_transaksi,
                        'donatur_id': donatur_id,
                        'akad_donasi_id': akad_donasi_id,
                        'metoda_pembayaran_id' : metoda_pembayaran,
                        'bank_tujuan_id' : banks_id,
                        'mata_uang' : mata_uang,
                        'akad_donasi_rekening_id' : va_int,
                        'state' : 'confirm',
                    }

            kolektifs = request.env['iuran.kolektif'].sudo().create(iuran_head)

            iuran_vals = {
                    'kolektif_id' : kolektifs.id,
                    'kam' : member_id.id,
                    'pam': pam,
                    'iwa': iwa,
                    'ifa': ifa,
                    'nominal': nominal,
                    'jml_bulan': jml_bulan,
                    'awal_periode_id': awal_periode_id,
                }
            donasis1 = request.env['iuran'].sudo().create(iuran_vals)

            norek = str(donasis.akad_donasi_rekening_id)    
            akad_donasi_rekening_id_text = norek[0:4] + "." + norek[4:8] + "." + norek[8:12] + "." + norek[12:16];

            data = {
                    "no_transaksi"      : str(no_transaksi),
                    "donatur_id"        : str(donatur_id),
                    "akad_donasi_id"    : str(akad_donasi_id),
                    "metoda_pembayaran" : str(metoda_pembayaran),
                    "banks_id"          : str(banks_id),
                    'mata_uang'         : str(mata_uang),
                    'akad_donasi_rekening_id' : str(va_int),
                }

            bayar.append(data)

        return Response(json.dumps(bayar))


    @http.route('/iuran/create_member_api', type='http', auth='public', website=True, cors='*', content = 'noindex' , sitemap=False)
    def create_member_api_view(self, **post):
        nama = post.get('nama')
        login = post.get('login')
        email = post.get('email')
        jenis_kelamin = post.get('jenis_kelamin')
        kam = post.get('kam')
        posisi = post.get('posisi')
        tipe = post.get('tipe')
        wilayah = post.get('wilayah')
        daerah = post.get('daerah')
        cabang = post.get('cabang')
        rating = post.get('rating')

        # /iuran/create_member_api?token=eferewr32432dfdsfdsfs321321
        token = post.get('token')
        period = []
        if token == 'eferewr32432dfdsfdsfs321321' :
            if kam :
                members = request.env['member.register'].sudo().search([('kam','=',kam)], limit=1)
            else :
                members = request.env['member.register'].sudo().search([('telepon','=',login)], limit=1)

            if not members :
                member_vals = {
                        'name': nama,
                        'telepon': login,
                        'email': email,
                        'jenis_kelamin': jenis_kelamin,
                        'kam': kam,
                        'function': posisi,
                        'tipe': tipe,
                        'wilayah': wilayah,
                        'daerah': daerah,
                        'cabang': cabang,
                        'rating': rating,
                        'uang_pangkal': 1,
                        'active': 1,
                    }
            
                users = request.env['member.register'].sudo().create(member_vals)

    @http.route('/iuran/iuran_temp_api', type='http', auth='public', website=True, cors='*', content = 'noindex' , sitemap=False)
    def iuran_temp_api_view(self, **get):
        # /iuran/iuran_temp_api?token=eferewr32432dfdsfdsfs321321
        token = get.get('token')
        kolektif_id = get.get('kolektif_id')
        iuran = []
        if token == 'eferewr32432dfdsfdsfs321321' :
            iurans = request.env['iuran.temp'].sudo().search([('kolektif_id', '=', int(kolektif_id))])
            for pen in iurans:
                data = {
                        # "kolektif_id"     : str(pen.kolektif_id),
                        "id"                : str(pen.id),
                        "name"              : str(pen.kam.name),
                        "telepon"           : str(pen.kam.telepon),
                        "transaksi"         : str(pen.transaksi),
                        "tanggal"           : str(pen.tanggal),
                        "kam"               : str(pen.kam.kam),
                        "awal_periode"      : str(pen.awal_periode_id.name),
                        "jml_bulan"         : str(pen.jml_bulan),
                        "pam"               : pen.pam,
                        "iwa"               : pen.iwa,
                        "ifa"               : pen.ifa,
                        "iuran"             : pen.iuran,
                        "nominal"           : pen.nominal,
                }

                iuran.append(data)
        return Response(json.dumps(iuran))



