from odoo import http
from odoo.osv import osv
from odoo import models, api
from odoo.http import request
import time
from datetime import datetime
from pytz import timezone
from odoo.http import Response
from bs4 import BeautifulSoup
import json



class Website_program_api(http.Controller):
    @http.route('/program_is_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def program_is_api(self, **get):
        cr, uid, context = request.cr, request.uid, request.context

        j = request.env['jam.class']
        curr_user = request.env.user;
        id = get.get('id')
        name = get.get('query')
        pilar_id = get.get('pilar')
        wilayah_id = get.get('region')

        sort_nominal = get.get('nominal')
        sort_date = get.get('sorting_date')

        if not id:
            id = "%"
            id_sign = "like"
        else:
            id = int(id)
            id_sign = "="

        if not name:
            name = "%"

        if not pilar_id:
            pilar_id = "%"
            pilar_sign = "like"
        else:
            pilar_id = int(pilar_id)
            pilar_sign = "="

        if not wilayah_id:
            wilayah_id = "%"
            wilayah_sign = "like"
        else:
            wilayah_id = int(wilayah_id)
            wilayah_sign = "="

        order_value = ""
        if sort_nominal:
            if sort_nominal.lower() == "higest":
                order_value = "nominal desc"
            elif sort_nominal.lower() == "lowest":
                order_value = "nominal asc"

        if sort_date:
            if order_value != "":
                order_value += ","
            if sort_date.lower() == "latest":
                order_value += "mulai desc"
            elif sort_date.lower() == "eldest":
                order_value += "mulai asc"

        programs = request.env['program.penyaluran'].sudo().search(
            [('akad_donasi_id', '=', 2), ('active', '=', '1'), ('state', '=', 'approved'),
             ('id', id_sign, id), ('pilar_id', pilar_sign, pilar_id), ('wilayah_id', wilayah_sign, wilayah_id),
             ('name', 'ilike', name), ('activemobile','=',True)], order = order_value)

        program = []
        for pro in programs:
            image_html = pro.image  # urllib2.urlopen("http://imgur.com")
            if image_html is None:
                image_html = ""
            elif image_html == False:
                image_html = ""
            soup = BeautifulSoup(image_html)
            image = ""
            # data = ""
            cr.execute(
                "SELECT COUNT(DISTINCT(donatur_id)) as jml FROM donasi where state = 'paid' and akad_donasi_id <= 3 and program_penyaluran_id = " + str(pro.id))
            # jml = 0;
            for res in cr.dictfetchall():
                donatur = res['jml'];

            # donasis = request.env['donasi'].sudo().search([('state', '=', 'paid'), ('program_penyaluran_id', '=', pro.id), '|', '|', ('akad_donasi_id.id', '=', 1), ('akad_donasi_id.id', '=', 2), ('akad_donasi_id.id', '=', 3)])
            donasis = request.env['donasi'].sudo().search([('state', '=', 'paid'), ('program_penyaluran_id', '=', pro.id), ('akad_donasi_id.id', '<=', 3)])
            sum_donasi = 0;

            for don in donasis:
                sum_donasi += float(don.idr_nominal);
            sum_donasi = sum_donasi;

            for img in soup.findAll('img'):
                if str(img.get('src')) is None:
                    data = ""
                else:
                    data = str(http.request.env['ir.config_parameter'].get_param('web.base.url')) + str(img.get('src'))
                image = data

            sisa_quota = -1
            if pro.quota_id.id:
                program_quota = request.env['program.quota'].sudo().search([('id', '=', pro.quota_id.id)])
                if program_quota:
                    sisa_quota = program_quota.sisa_quota

            data = {
                "program_type": "infaq",
                "id": str(pro.id),
                "name": str(pro.name),
                # "data_pendukung": str(pro.data_pendukung),
                "pilar_id": str(pro.pilar_id.id),
                "pilar_name": str(pro.pilar_id.name),
                # "info": str(pro.info),
                "tanggal_mulai": str(pro.mulai),
                "tanggal_akhir": str(pro.selesai),
                "tipe": str(pro.tipe),
                "deskripsi": pro.deskripsi,
                "state": str(pro.state),
                "active": str(pro.active),
                "wilayah_id": str(pro.wilayah_id.id),
                "wilayah": str(pro.wilayah_id.name),
                "jumlah_donatur": donatur,
                "mata_uang": str(pro.mata_uang.name),
                "nominal_tercapai": str(int(sum_donasi)),
                "nominal_min": str(int(pro.nominal_min)),
                "sisa_quota": str(sisa_quota),
                # "akad_donasi_id": str(pro.akad_donasi_id.id),
                "image": str(image),
                "showinslider": str(pro.showinslider),
            }

            program.append(data);
        return Response(json.dumps(program))

class Website_qurban_api(http.Controller):
    @http.route('/qurban_is_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def program_is_api(self, **get):
        cr, uid, context = request.cr, request.uid, request.context

        j = request.env['jam.class']
        curr_user = request.env.user;
        id = get.get('id')
        name = get.get('query')
        pilar_id = get.get('pilar')
        wilayah_id = get.get('region')

        sort_nominal = get.get('nominal')
        sort_date = get.get('sorting_date')

        if not id:
            id = "%"
            id_sign = "like"
        else:
            id = int(id)
            id_sign = "="

        if not name:
            name = "%"

        if not pilar_id:
            pilar_id = "%"
            pilar_sign = "like"
        else:
            pilar_id = int(pilar_id)
            pilar_sign = "="

        if not wilayah_id:
            wilayah_id = "%"
            wilayah_sign = "like"
        else:
            wilayah_id = int(wilayah_id)
            wilayah_sign = "="

        order_value = ""
        if sort_nominal:
            if sort_nominal.lower() == "higest":
                order_value = "nominal desc"
            elif sort_nominal.lower() == "lowest":
                order_value = "nominal asc"

        if sort_date:
            if order_value != "":
                order_value += ","
            if sort_date.lower() == "latest":
                order_value += "mulai desc"
            elif sort_date.lower() == "eldest":
                order_value += "mulai asc"

        # programs = request.env['program.penyaluran'].sudo().search(
        #     [('akad_donasi_id', '=', 7), ('active', '=', '1'), ('state', '=', 'approved'),
        #      ('id', id_sign, id), ('pilar_id', pilar_sign, pilar_id), ('wilayah_id', wilayah_sign, wilayah_id),
        #      ('name', 'ilike', name), ('activemobile','=',True)], order = order_value)

        programs = request.env['program.penyaluran'].sudo().search(
            [('akad_donasi_id', '=', 7), ('active', '=', '1'), ('state', '=', 'approved'),
             ('activemobile','=',True)], order = order_value)

        program = []
        for pro in programs:
            image_html = pro.image  # urllib2.urlopen("http://imgur.com")
            if image_html is None:
                image_html = ""
            elif image_html == False:
                image_html = ""
            soup = BeautifulSoup(image_html)
            image = ""
            # data = ""
            cr.execute(
                "SELECT COUNT(DISTINCT(donatur_id)) as jml FROM donasi where state = 'paid' and akad_donasi_id = 7 and program_penyaluran_id = " + str(pro.id))
            # jml = 0;
            for res in cr.dictfetchall():
                donatur = res['jml'];

            # donasis = request.env['donasi'].sudo().search([('state', '=', 'paid'), ('program_penyaluran_id', '=', pro.id), '|', '|', ('akad_donasi_id.id', '=', 1), ('akad_donasi_id.id', '=', 2), ('akad_donasi_id.id', '=', 3)])
            donasis = request.env['donasi'].sudo().search([('state', '=', 'paid'), ('program_penyaluran_id', '=', pro.id), ('akad_donasi_id.id', '=', 7)])
            sum_donasi = 0;

            for don in donasis:
                sum_donasi += float(don.idr_nominal);
            sum_donasi = sum_donasi;

            for img in soup.findAll('img'):
                if str(img.get('src')) is None:
                    data = ""
                else:
                    data = str(http.request.env['ir.config_parameter'].get_param('web.base.url')) + str(img.get('src'))
                image = data

            sisa_quota = -1
            if pro.quota_id.id:
                program_quota = request.env['program.quota'].sudo().search([('id', '=', pro.quota_id.id)])
                if program_quota:
                    sisa_quota = program_quota.sisa_quota

            data = {
                "program_type": "infaq",
                "id": str(pro.id),
                "name": str(pro.name),
                # "data_pendukung": str(pro.data_pendukung),
                "pilar_id": str(pro.pilar_id.id),
                "pilar_name": str(pro.pilar_id.name),
                # "info": str(pro.info),
                "tanggal_mulai": str(pro.mulai),
                "tanggal_akhir": str(pro.selesai),
                "tipe": str(pro.tipe),
                "deskripsi": pro.deskripsi,
                "state": str(pro.state),
                "active": str(pro.active),
                "wilayah_id": str(pro.wilayah_id.id),
                "wilayah": str(pro.wilayah_id.name),
                "jumlah_donatur": donatur,
                "mata_uang": str(pro.mata_uang.name),
                "nominal_tercapai": str(int(sum_donasi)),
                "nominal_min": str(int(pro.nominal_min)),
                "sisa_quota": str(sisa_quota),
                # "akad_donasi_id": str(pro.akad_donasi_id.id),
                "image": str(image),
                "showinslider": str(pro.showinslider),
            }

            program.append(data);
        return Response(json.dumps(program))

    @http.route('/program_cf_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def program_cf_api_view(self, **get):
        cr, uid, context = request.cr, request.uid, request.context

        j = request.env['jam.class']
        curr_user = request.env.user;

        id = get.get('id')
        name = get.get('query')
        # pilar_id = get.get('pilar')
        wilayah_id = get.get('region')
        showinslider = get.get('showinslider')
        showinfrontend = get.get('showinfrontend')

        sort_nominal = get.get('nominal')
        sort_date = get.get('sorting_date')

        akses = get.get('akses')

        if not id:
            id = "%"
            id_sign = "like"
        else:
            id = int(id)
            id_sign = "="

        if not name:
            name = "%"

        # if not pilar_id:
        #     pilar_id = "%"
        #     pilar_sign = "like"
        # else:
        #     pilar_id = int(pilar_id)
        #     pilar_sign = "="

        if not wilayah_id:
            wilayah_id = "%"
            wilayah_sign = "like"
        else:
            wilayah_id = int(wilayah_id)
            wilayah_sign = "="

        order_value = "id desc"
        if sort_nominal:
            if sort_nominal.lower() == "higest":
                order_value = "nominal desc"
            elif sort_nominal.lower() == "lowest":
                order_value = "nominal asc"

        if sort_date:
            if order_value != "":
                order_value += ","
            if sort_date.lower() == "latest":
                order_value += "mulai desc"
            elif sort_date.lower() == "eldest":
                order_value += "mulai asc"

        tanggal = datetime.today().strftime('%Y-%m-%d %H:%M:%S')
        # print('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_tanggal',tanggal)

        if showinslider :
            programs = request.env['program.penyaluran'].sudo().search(
                [('akad_donasi_id', '=', 4), ('active', '=', '1'), ('state', '=', 'approved'),
                 ('showinslider', '=', showinslider), ('activemobile', '=', True),
                 ('id', id_sign, id), ('wilayah_id', wilayah_sign, wilayah_id),
                 ('name', 'ilike', name),('selesai', '>=', tanggal)], order=order_value)
        else :
            if showinfrontend :
                programs = request.env['program.penyaluran'].sudo().search(
                    [('akad_donasi_id', '=', 4), ('active', '=', '1'), ('state', '=', 'approved'),
                     ('showinfrontend', '=', showinfrontend), ('activemobile', '=', True),
                     ('id', id_sign, id), ('wilayah_id', wilayah_sign, wilayah_id),
                     ('name', 'ilike', name),('selesai', '>=', tanggal)], order=order_value)
            else :
                if akses == 'web':
                    programs = request.env['program.penyaluran'].sudo().search(
                        [('akad_donasi_id', '=', 4), ('active', '=', '1'), ('state', '=', 'approved'),
                         ('id', id_sign, id), ('wilayah_id', wilayah_sign, wilayah_id),
                         ('name', 'ilike', name),('selesai', '>=', tanggal)], order=order_value)
                else:
                    programs = request.env['program.penyaluran'].sudo().search(
                        [('akad_donasi_id', '=', 4), ('active', '=', '1'), ('state', '=', 'approved'),
                         ('id', id_sign, id), ('wilayah_id', wilayah_sign, wilayah_id), ('activemobile', '=', True),
                         ('name', 'ilike', name),('selesai', '>=', tanggal)], order=order_value)

        program = []
        for pro in programs:
            image_html = pro.image  # urllib2.urlopen("http://imgur.com")
            if image_html is None:
                image_html = ""
            elif image_html == False:
                image_html = ""
            soup = BeautifulSoup(image_html)
            image = ""
            # data = ""

            cr.execute(
                # "SELECT COUNT(DISTINCT(donatur_id)) as jml FROM donasi where state = 'paid' and akad_donasi_id = 4 and program_penyaluran_id = " + str(pro.id))
                "SELECT COUNT(donatur_id) as jml FROM donasi where state = 'paid' and akad_donasi_id = 4 and program_penyaluran_id = " + str(pro.id))
            # jml = 0;
            for res in cr.dictfetchall():
                donatur = res['jml'];

            donasis = request.env['donasi'].sudo().search(
                [('state', '=', 'paid'), ('program_penyaluran_id', '=', pro.id), ('akad_donasi_id.id', '=', 4)])
            sum_donasi = 0;
            for don in donasis:
                sum_donasi += float(don.idr_nominal);
            sum_donasi = sum_donasi;

            for img in soup.findAll('img'):
                if str(img.get('src')) is None:
                    data = ""
                else:
                    data = str(http.request.env['ir.config_parameter'].get_param('web.base.url')) + str(img.get('src'))
                image = data
                image = image.replace('http://localhost:8070/', 'https://zisindosat.org/')
                image = image.replace('http://zisindosat.org/', 'https://zisindosat.org/')

            sub_slider_html = pro.sub_slider  # urllib2.urlopen("http://imgur.com")
            if sub_slider_html is None:
                sub_slider_html = ""
            elif sub_slider_html == False:
                sub_slider_html = ""
            soup = BeautifulSoup(sub_slider_html)
            sub_slider = ""
            data_slider = ""
            for img in soup.findAll('img'):
                if str(img.get('src')) is None:
                    data_slider = ""
                else:
                    data_slider = str(http.request.env['ir.config_parameter'].get_param('web.base.url')) + str(img.get('src'))

                sub_slider = data_slider
                sub_slider = sub_slider.replace('http://localhost:8070/', 'https://zisindosat.org/')
                sub_slider = sub_slider.replace('http://zisindosat.org/', 'https://zisindosat.org/')
                # sub_slider_html = sub_slider_html.replace(str(img.get('src')), sub_slider)

            link_slider = ""
            link_target = ""
            for lnk in soup.findAll('a'):
                if str(lnk.get('src')) is None:
                    link_slider = ""
                else:
                    link_slider = str(lnk.get('href'))

                if str(lnk.get('target')) is None:
                    link_target = ""
                else:
                    link_target = str(lnk.get('target'))

            # print pro.deskripsi_html;
            desc_html = pro.deskripsi_html;
            deskripsi_html = desc_html.replace('<img src="/', '<img src="https://zisindosat.org/')

            sisa_quota = -1
            if pro.quota_id.id:
                program_quota = request.env['program.quota'].sudo().search([('id', '=', pro.quota_id.id)])
                if program_quota:
                    sisa_quota = program_quota.sisa_quota

            url = 'https://matahatimu.org/program/' + str(pro.id)

            val_data = {
                "program_type": "crowdfunding",
                "id": str(pro.id),
                "name": str(pro.name),
                "create_name": str(pro.create_uid.name),

                # "data_pendukung": str(pro.data_pendukung),
                "pilar_id": str(pro.pilar_id.id),
                "pilar_name": str(pro.pilar_id.name),
                # "info": str(pro.info),
                "tanggal_mulai": str(pro.mulai),
                "tanggal_akhir": str(pro.selesai),
                "tipe": str(pro.tipe),
                "deskripsi": pro.deskripsi,
                "state": str(pro.state),
                "active": str(pro.active),
                "wilayah_id": str(pro.wilayah_id.id),
                "wilayah": str(pro.wilayah_id.name),
                "jumlah_donatur": donatur,
                "mata_uang": str(pro.mata_uang.name),
                "nominal_target": str(int(pro.nominal)),
                "nominal_tercapai": str(int(sum_donasi)),
                "progress_donasi": str(int(pro.progress_donasi)),
                "nominal_min": str(int(pro.nominal_min)),
                "sisa_quota": str(sisa_quota),
                # "akad_donasi_id": str(pro.akad_donasi_id.id),
                "image": str(image),
                "sub_slider": str(sub_slider),
                # "sub_slider_html": str(sub_slider_html),
                "link_slider": str(link_slider),
                "link_target": str(link_target),
                # "showinslider": str(pro.showinslider),
                # "showinfrontend": str(pro.showinfrontend),
                "deskripsi_html": deskripsi_html,
                "sisa_hari": str(pro.sisa_hari),
                "url": url,
            }

            program.append(val_data);
        return Response(json.dumps(program))

    @http.route('/program_zk_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def program_zk_api_view(self, **get):
        cr, uid, context = request.cr, request.uid, request.context

        j = request.env['jam.class']
        curr_user = request.env.user;

        id = get.get('id')
        name = get.get('query')
        # pilar_id = get.get('pilar')
        # wilayah_id = get.get('region')
        # showinslider = get.get('showinslider')
        # showinfrontend = get.get('showinfrontend')

        # sort_nominal = get.get('nominal')
        # sort_date = get.get('sorting_date')

        # akses = get.get('akses')

        if not id:
            id = "%"
            id_sign = "like"
        else:
            id = int(id)
            id_sign = "="

        if not name:
            name = "%"

        # if not pilar_id:
        #     pilar_id = "%"
        #     pilar_sign = "like"
        # else:
        #     pilar_id = int(pilar_id)
        #     pilar_sign = "="

        # if not wilayah_id:
        #     wilayah_id = "%"
        #     wilayah_sign = "like"
        # else:
        #     wilayah_id = int(wilayah_id)
        #     wilayah_sign = "="
        #
        # order_value = ""
        # if sort_nominal:
        #     if sort_nominal.lower() == "higest":
        #         order_value = "nominal desc"
        #     elif sort_nominal.lower() == "lowest":
        #         order_value = "nominal asc"
        #
        # if sort_date:
        #     if order_value != "":
        #         order_value += ","
        #     if sort_date.lower() == "latest":
        #         order_value += "mulai desc"
        #     elif sort_date.lower() == "eldest":
        #         order_value += "mulai asc"

        programs = request.env['program.penyaluran'].sudo().search(
            [('akad_donasi_id', '=', 1), ('active', '=', '1'), ('state', '=', 'approved'),
             ('id', id_sign, id), ('name', 'ilike', name)])

        program = []
        for pro in programs:
            image_html = pro.image  # urllib2.urlopen("http://imgur.com")
            if image_html is None:
                image_html = ""
            elif image_html == False:
                image_html = ""
            soup = BeautifulSoup(image_html)
            image = ""
            # data = ""

            cr.execute(
                "SELECT COUNT(DISTINCT(donatur_id)) as jml FROM donasi where state = 'paid' and akad_donasi_id = 4 and program_penyaluran_id = " + str(pro.id))
            # jml = 0;
            for res in cr.dictfetchall():
                donatur = res['jml'];

            donasis = request.env['donasi'].sudo().search(
                [('state', '=', 'paid'), ('program_penyaluran_id', '=', pro.id), ('akad_donasi_id.id', '=', 4)])
            sum_donasi = 0;
            for don in donasis:
                sum_donasi += float(don.idr_nominal);
            sum_donasi = sum_donasi;

            for img in soup.findAll('img'):
                if str(img.get('src')) is None:
                    data = ""
                else:
                    data = str(http.request.env['ir.config_parameter'].get_param('web.base.url')) + str(img.get('src'))
                image = data
                image = image.replace('http://localhost:8070/', 'https://zisindosat.org/')
                image = image.replace('http://zisindosat.org/', 'https://zisindosat.org/')

            sub_slider_html = pro.sub_slider  # urllib2.urlopen("http://imgur.com")
            if sub_slider_html is None:
                sub_slider_html = ""
            elif sub_slider_html == False:
                sub_slider_html = ""
            soup = BeautifulSoup(sub_slider_html)
            sub_slider = ""
            data_slider = ""
            for img in soup.findAll('img'):
                if str(img.get('src')) is None:
                    data_slider = ""
                else:
                    data_slider = str(http.request.env['ir.config_parameter'].get_param('web.base.url')) + str(img.get('src'))
                sub_slider = data_slider
                sub_slider = sub_slider.replace('http://localhost:8070/', 'https://zisindosat.org/')
                sub_slider = sub_slider.replace('http://zisindosat.org/', 'https://zisindosat.org/')

            # print pro.deskripsi_html;
            desc_html = pro.deskripsi_html;
            deskripsi_html = desc_html.replace('<img src="/', '<img src="https://zisindosat.org/')

            sisa_quota = -1
            if pro.quota_id.id:
                program_quota = request.env['program.quota'].sudo().search([('id', '=', pro.quota_id.id)])
                if program_quota:
                    sisa_quota = program_quota.sisa_quota

            list_zakats = request.env['ekoziska.zakat'].sudo().search([('id', '=', pro.zakat_id.id), ('active', '=', '1')])
            zakat = ""
            nilai_nishab = ""
            remark = ""

            for zak in list_zakats:
                zakat = str(zak.zakat)
                nilai_nishab = str(zak.nilai_nishab)
                remark = str(zak.remark)

            val_data = {
                "program_type": "zakat",
                "id": str(pro.id),
                "name": str(pro.name),
                # "data_pendukung": str(pro.data_pendukung),
                "pilar_id": str(pro.pilar_id.id),
                "pilar_name": str(pro.pilar_id.name),
                # "info": str(pro.info),
                "tanggal_mulai": str(pro.mulai),
                "tanggal_akhir": str(pro.selesai),
                "tipe": str(pro.tipe),
                "deskripsi": pro.deskripsi,
                "state": str(pro.state),
                "active": str(pro.active),
                "wilayah_id": str(pro.wilayah_id.id),
                "wilayah": str(pro.wilayah_id.name),
                "jumlah_donatur": donatur,
                "mata_uang": str(pro.mata_uang.name),
                "nominal_target": str(int(pro.nominal)),
                "nominal_tercapai": str(int(sum_donasi)),
                "progress_donasi": str(int(pro.progress_donasi)),
                "nominal_min": str(int(pro.nominal_min)),
                "sisa_quota": str(sisa_quota),
                # "akad_donasi_id": str(pro.akad_donasi_id.id),
                "image": str(image),
                "sub_slider": str(sub_slider),
                # "showinslider": str(pro.showinslider),
                # "showinfrontend": str(pro.showinfrontend),
                "deskripsi_html": deskripsi_html,
                "sisa_hari": str(pro.sisa_hari),
                "zakat": zakat,
                "nilai_nishab": nilai_nishab,
                "remark": remark,
            }

            program.append(val_data);
        return Response(json.dumps(program))

    @http.route('/event_program_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def event_program_api_view(self, **get):
        cr, uid, context = request.cr, request.uid, request.context

        j = request.env['jam.class']
        curr_user = request.env.user;

        limit = get.get('limit')

        programs = request.env['program.penyaluran'].sudo().search(
            [('active', '=', '1'), ('state', '=', 'approved'),
             ('showinevent', '=', True)])

        program = []
        for pro in programs:
            image_html = pro.image_sm  # urllib2.urlopen("http://imgur.com")
            if image_html is None:
                image_html = ""
            elif image_html == False:
                image_html = ""
            soup = BeautifulSoup(image_html)
            image = ""
            # data = ""

            cr.execute(
                "SELECT COUNT(DISTINCT(donatur_id)) as jml FROM donasi where state = 'paid' and akad_donasi_id = 4 and program_penyaluran_id = " + str(pro.id))
            # jml = 0;
            for res in cr.dictfetchall():
                donatur = res['jml'];

            donasis = request.env['donasi'].sudo().search(
                [('state', '=', 'paid'), ('program_penyaluran_id', '=', pro.id)])
            sum_donasi = 0;
            for don in donasis:
                sum_donasi += float(don.idr_nominal);
            sum_donasi = sum_donasi;

            for img in soup.findAll('img'):
                if str(img.get('src')) is None:
                    data = ""
                else:
                    data = str(http.request.env['ir.config_parameter'].get_param('web.base.url')) + str(img.get('src'))
                image = data
                image = image.replace('http://localhost:8070/', 'https://zisindosat.org/')
                image = image.replace('http://zisindosat.org/', 'https://zisindosat.org/')

            sub_slider_html = pro.sub_slider  # urllib2.urlopen("http://imgur.com")
            if sub_slider_html is None:
                sub_slider_html = ""
            elif sub_slider_html == False:
                sub_slider_html = ""
            soup = BeautifulSoup(sub_slider_html)
            sub_slider = ""
            data_slider = ""
            for img in soup.findAll('img'):
                if str(img.get('src')) is None:
                    data_slider = ""
                else:
                    data_slider = str(http.request.env['ir.config_parameter'].get_param('web.base.url')) + str(img.get('src'))
                sub_slider = data_slider
                sub_slider = sub_slider.replace('http://localhost:8070/', 'https://zisindosat.org/')
                sub_slider = sub_slider.replace('http://zisindosat.org/', 'https://zisindosat.org/')

            # print pro.deskripsi_html;
            desc_html = pro.deskripsi_html;
            deskripsi_html = desc_html.replace('<img src="/', '<img src="https://zisindosat.org/')

            sisa_quota = -1
            if pro.quota_id.id:
                program_quota = request.env['program.quota'].sudo().search([('id', '=', pro.quota_id.id)])
                if program_quota:
                    sisa_quota = program_quota.sisa_quota

            val_data = {
                "program_type": pro.akad_donasi_id.name,
                "id": str(pro.id),
                "name": str(pro.name),
                # "data_pendukung": str(pro.data_pendukung),
                "pilar_id": str(pro.pilar_id.id),
                "pilar_name": str(pro.pilar_id.name),
                # "info": str(pro.info),
                "tanggal_mulai": str(pro.mulai),
                "tanggal_akhir": str(pro.selesai),
                "tipe": str(pro.tipe),
                "deskripsi": pro.deskripsi,
                "state": str(pro.state),
                "active": str(pro.active),
                "wilayah_id": str(pro.wilayah_id.id),
                "wilayah": str(pro.wilayah_id.name),
                "jumlah_donatur": donatur,
                "mata_uang": str(pro.mata_uang.name),
                "nominal_target": str(int(pro.nominal)),
                "nominal_tercapai": str(int(sum_donasi)),
                "progress_donasi": str(int(pro.progress_donasi)),
                "nominal_min": str(int(pro.nominal_min)),
                "sisa_quota": str(sisa_quota),
                # "akad_donasi_id": str(pro.akad_donasi_id.id),
                "image": str(image),
                "sub_slider": str(sub_slider),
                # "showinslider": str(pro.showinslider),
                # "showinfrontend": str(pro.showinfrontend),
                "deskripsi_html": deskripsi_html,
                "sisa_hari": str(pro.sisa_hari),

            }

            program.append(val_data);
        return Response(json.dumps(program))

    @http.route('/program_jml_cf_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def program_jml_cf_api_view(self, **get):

        jml_program_penyaluran = request.env['program.penyaluran'].sudo().search([('state','=','approved'),('akad_donasi_id.id','=',4),('showinfrontend','=',True)])
        jml_program_penyaluran = len(jml_program_penyaluran);

        program = []
        data = {
            "jml_frontend": jml_program_penyaluran,
        }

        program.append(data);
        return Response(json.dumps(program))

    @http.route('/wilayah_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def wilayah_api_view(self, **get):
        j = request.env['jam.class']
        curr_user = request.env.user;
        areas = request.env['area.penyaluran'].sudo().search([('active', '=', True)])

        area = []
        for ar in areas:
            data = {
                "id": str(ar.id),
                "kode": str(ar.kode),
                "name": str(ar.name),
            }
            area.append(data);
        return Response(json.dumps(area))

    @http.route('/kabupaten_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def kabupaten_api_view(self, **get):
        # /kabupaten_api?wilayah_id=12&token=eferewr32432dfdsfdsfs321321
        j = request.env['jam.class']
        curr_user = request.env.user;
        wilayah_id = get.get('wilayah_id')
        token = get.get('token')
        area = []
        if wilayah_id and token == 'eferewr32432dfdsfdsfs321321' :
            area_lines = request.env['area.penyaluran.line'].sudo().search([('active', '=', True),('penyaluran_id.id', '=', wilayah_id)])
            for ar in area_lines:
                data = {
                    "wilayah": str(ar.penyaluran_id.name),
                    "id": str(ar.id),
                    # "kode": str(ar.kode),
                    "name": str(ar.name),
                }
                area.append(data);
        return Response(json.dumps(area))

    @http.route('/program_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def program_api_view(self, **get):
        # /program_api?wilayah_id=12&kab_id=12&token=eferewr32432dfdsfdsfs321321
        wilayah_id = get.get('wilayah_id')
        kab_id = get.get('kab_id')
        akad_donasi_nm = get.get('akad_donasi_nm')
        akad_donasi_nm = str(akad_donasi_nm)
        token = get.get('token')
   
        # print('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_wil',wilayah_id,akad_donasi_nm)
        program = []
        if wilayah_id and token == 'eferewr32432dfdsfdsfs321321' :
            if kab_id :
                programs = request.env['program.penyaluran'].sudo().search([('state','=','approved'),('akad_donasi_id.name','=',akad_donasi_nm),('wilayah_id.id','=',wilayah_id),('kab_id.id','=',kab_id)])
            else :
                programs = request.env['program.penyaluran'].sudo().search([('state','=','approved'),('akad_donasi_id.name','=',akad_donasi_nm),('wilayah_id.id','=',wilayah_id)])
            
            for prg in programs:
                data = {
                    "id": str(prg.id),
                    "wilayah_id": str(prg.wilayah_id.id),
                    "kab_id": str(prg.kab_id.id),
                    "name": str(prg.name),
                    "state": str(prg.state),
                    "akad_donasi_id": str(prg.akad_donasi_id.id),
                }

                program.append(data);
        return Response(json.dumps(program))

    @http.route('/bank_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def bank_api_view(self, **get):
        j = request.env['jam.class']
        curr_user = request.env.user;
        banks = request.env['res.bank'].sudo().search([('active', '=', True), ('active_va', '=', True)])

        bank = []
        for bnk in banks:
            data = {
                "id": str(bnk.id),
                "name": str(bnk.name),
            }

            bank.append(data);
        return Response(json.dumps(bank))

    @http.route('/currency_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def currency_api_view(self, **get):
        j = request.env['jam.class']
        curr_user = request.env.user;
        currencies = request.env['res.currency'].sudo().search([('active', '=', True)])

        currency = []
        for cur in currencies:
            data = {
                "id": str(cur.id),
                "name": str(cur.name),
            }

            currency.append(data);
        return Response(json.dumps(currency))

    @http.route('/pilar_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def pilar_api_view(self, **get):
        j = request.env['jam.class']
        curr_user = request.env.user;
        pilars = request.env['ekoziska.pilar'].sudo().search([('active', '=', True)])

        pilar = []
        for pil in pilars:
            data = {
                "id": str(pil.id),
                "name": str(pil.name),
            }

            pilar.append(data);
        return Response(json.dumps(pilar))

    @http.route('/program_api_sql', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def program_api_sql_view(self, **get):
        cr, uid, context = request.cr, request.uid, request.context
        sql = "select program.id, pilar.name as pilar, program.name, area.id as wilayah_id, area.name as wilayah, " \
              "       mulai, selesai, coalesce(deskripsi, '') as deskripsi, program.nominal, " \
              "       coalesce(image_file, '') as image_file, coalesce(sum(donasi.nominal), 0) as nominal_received " \
              "from program_penyaluran program " \
              "     left join zis_pilar pilar on program.pilar_id = pilar.id " \
              "     left join area_penyaluran area on program.wilayah_id = area.id " \
              "     left join donasi on program.id = donasi.program_penyaluran_id " \
              "where program.active = true "
        id = get.get('id');
        program = []

        if id:
            sql += "and program.id = " + id
        sql += "group by program.id, pilar.name, program.name, area.id, area.name, " \
               "     mulai, selesai, deskripsi, program.nominal, image_file " \
               "order by program.id desc"

        cr.execute(sql)
        for pro in cr.dictfetchall():
            try:
                dateSelesai = parser.parse(pro["selesai"]).date().strftime('%d-%b-%Y')
            except:
                dateSelesai = ""

            data = {
                "id": str(pro["id"]),
                "pilar": pro["pilar"],
                "name": pro["name"],
                "wilayah_id": str(pro["wilayah_id"]),
                "wilayah": pro["wilayah"],
                "mulai": pro["mulai"],
                "selesai": dateSelesai,
                "deskripsi": pro["deskripsi"],
                "nominal": str(pro["nominal"]),
                "nominal_received": str(pro["nominal_received"]),
                "image_file": "http://144.217.66.81:8069/web/image/website.s_background_image_03",  # pro["image_file"],
            }
            program.append(data);
            # print(program)

        return Response(json.dumps(program))

    @http.route('/program_is_sql_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def program_is_sql_api(self, **get):
        cr, uid, context = request.cr, request.uid, request.context
        program = []
        sql = "select program.id, program.name "
        sql +="from program_penyaluran program"
        cr.execute(sql)
        for pro in cr.dictfetchall():
            try:
                dateSelesai = parser.parse(pro["selesai"]).date().strftime('%d-%b-%Y')
            except:
                dateSelesai = ""

            data = {
                "id": str(pro["id"]),
                "name": pro["name"],
                # "pilar_id": str(pro["pilar_id"]),
                # "pilar_name": pro["pilar_name"],
                # "wilayah_id": str(pro["wilayah_id"]),
                # "wilayah": pro["wilayah"],
                # # "mulai": datetime.datetime.strptime(pro["mulai"], '%Y-%m-%d %H:%M:%p'),
                # "mulai": parser.parse(pro["mulai"]).date().strftime('%d-%b-%Y'),
                # "selesai": dateSelesai,
                # "deskripsi": pro["deskripsi"],
                # "nominal": str(pro["nominal"]),
                # "nominal_received": str(pro["nominal_received"]),
                # "image_file": "http://144.217.66.81:8069/web/image/website.s_background_image_03",  # pro["image_file"],
            }

            # data = {
            #     "id": str(pro.id),
            #     "name": str(pro.name),
            #     "data_pendukung": str(pro.data_pendukung),
            #     "pilar_id": str(pro.pilar_id.id),
            #     "pilar_name": str(pro.pilar_id.name),
            #     # "info": str(pro.info),
            #     "mulai": str(pro.mulai),
            #     "selesai": str(pro.selesai),
            #     "tipe": str(pro.tipe),
            #     "deskripsi": pro.deskripsi,
            #     "state": str(pro.state),
            #     "active": str(pro.active),
            #     "wilayah_id": str(pro.wilayah_id.id),
            #     "wilayah": str(pro.wilayah_id.name),
            #     "mata_uang": str(pro.mata_uang.name),
            #     "nominal": str(pro.nominal),
            #     # "akad_donasi_id": str(pro.akad_donasi_id.id),
            #     "image": str(image),
            # }

            
            program.append(data);
            # print(program)

        return Response(json.dumps(program))

    @http.route('/api/v1/blog', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def blog_api_view(self, **post):
        j = request.env['jam.class']
        curr_user = request.env.user;

        limit = 0;
        if (post.get('limit')) :
            limit = int(post.get('limit'));

        program = post.get('program')
        if program == '0' :
            blogs = request.env['blog.post'].sudo().search([('website_published', '=', True),('penyaluran_id', '=', False)], order='id desc', limit=limit)
        else :
            if program :
                program = program;
                id_sign = "=";
            else :
                program = "%";
                id_sign = "like";

            blogs = request.env['blog.post'].sudo().search([('website_published', '=', True),('penyaluran_id.id', id_sign, program)], order='id desc', limit=limit)

        prog = []
        for blo in blogs:
            image_html = blo.image_url  # urllib2.urlopen("http://imgur.com")
            if image_html is None:
                image_html = ""
            elif image_html == False:
                image_html = ""
            soup = BeautifulSoup(image_html)
            image_url = ""
            data = ""
            for img in soup.findAll('img'):
                if str(img.get('src')) is None:
                    data = ""
                else:
                    data = str(http.request.env['ir.config_parameter'].get_param('web.base.url')) + str(img.get('src'))
                image_url = data

            link_blog = '/blog/'+str(blo.blog_id.id)+'/post/'+str(blo.id);

            data = {
                "blog_id": str(blo.blog_id.id),
                "link_blog": link_blog,
                "name": blo.name,
                "subtitle": blo.subtitle,
                "program_id": str(blo.penyaluran_id.id),
                "wilayah_id": str(blo.wilayah_id.id),
                "post_date": str(blo.post_date),
                "description": blo.description,
                "image_url": str(image_url),
            }

            prog.append(data);
        return Response(json.dumps(prog))


    @http.route('/blog_cf_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def blog_cf_api_view(self, **get):
        j = request.env['jam.class']
        curr_user = request.env.user;
        program = get.get('program')
        id = get.get('id')

        if id :
            ids = id;
            ids_sign = "=";
        else :
            ids = "%";
            ids_sign = "like";



        if program == '0' :
            blogs = request.env['blog.post'].sudo().search([('website_published', '=', True),('id', ids_sign, ids),('penyaluran_id', '=', False),('website', '=', 'matahatimu')], order='id desc')
        else :
            if program :
                program = program;
                id_sign = "=";
            else :
                program = "%";
                id_sign = "like";

            blogs = request.env['blog.post'].sudo().search([('website_published', '=', True),('id', ids_sign, ids),('penyaluran_id.id', id_sign, program),'|',('penyaluran_id.akad_donasi_id.id', '=', '4'),('website', '=', 'matahatimu')], order='id desc')

        prog = []
        for blo in blogs:
            image_html = blo.image_url  # urllib2.urlopen("http://imgur.com")
            if image_html is None:
                image_html = ""
            elif image_html == False:
                image_html = ""
            soup = BeautifulSoup(image_html)
            image_url = ""
            data = ""
            for img in soup.findAll('img'):
                if str(img.get('src')) is None:
                    data = ""
                else:
                    data = str(http.request.env['ir.config_parameter'].get_param('web.base.url')) + str(img.get('src'))
                image_url = data
                image_url = image_url.replace('http://localhost:8070/', 'https://zisindosat.org/')
                image_url = image_url.replace('http://zisindosat.org/', 'https://zisindosat.org/')

            donasi = int(blo.penyaluran_id.donasi);

            desc_html = blo.content;
            content = desc_html.replace('<img src="/', '<img src="https://zisindosat.org/')

            data = {
                "id": str(blo.id),
                "blog_id": str(blo.blog_id.id),
                "name": blo.name,
                "subtitle": blo.subtitle,
                "program_id": str(blo.penyaluran_id.id),
                "post_date": str(blo.post_date),
                "nominal": str(blo.penyaluran_id.nominal),
                "donasi": str(donasi),
                "wilayah_id": str(blo.wilayah_id.id),
                "description": blo.description,
                "content": content,
                # "image": str(blo.image),
                "image_url": str(image_url),
            }

            prog.append(data);
        return Response(json.dumps(prog))

    @http.route('/program_cf_add_api', type='http', auth='public', methods=['POST'], csrf=False, website=True, content = 'noindex' , sitemap=False)
    def program_cf_add_api_view(self, **post):
        j = request.env['jam.class']
        curr_user = request.env.user;

        nama = post.get('nama') # program name
        mulai = post.get('mulai')
        selesai = post.get('selesai')
        wilayah_id = post.get('wilayah_id')
        tipe = post.get('tipe')
        mata_uang = post.get('mata_uang')
        nominal = post.get('nominal')
        deskripsi = post.get('deskripsi')
        content = post.get('content')
        image_url = post.get('image_url')
        
        # data_pendukung = post.get('data_pendukung')

        program_vals = {
            'name' : nama,
            'mulai': mulai,
            'selesai' : selesai,
            'wilayah_id' : wilayah_id,
            'tipe' : tipe,
            'mata_uang' : mata_uang,
            'nominal' : nominal,
            'akad_donasi_id' : 4,
            'deskripsi' : deskripsi,
            'deskripsi_html' : content,
            'image' : image_url,

            # 'data_pendukung' : data_pendukung,
        }

        programs = request.env['program.penyaluran'].sudo().create(program_vals)
        # print program_vals
        return http.local_redirect('http://matahatimu.org/' )

    @http.route('/quota_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def quota_api_view(self, **get):
        quotas = request.env['program.quota'].sudo().search([('id', '=', 1)])

        quota = []
        for quo in quotas:
            data = {
                "id": str(quo.id),
                "name": str(quo.name),
                "quota": str(quo.quota),
                "quantity_donasi": str(quo.quantity_donasi),
                "sisa_quota": str(quo.sisa_quota),
            }

            quota.append(data);
        return Response(json.dumps(quota))
