from odoo import http
from odoo.osv import osv
from odoo import models, api
from odoo.http import request
import time
from datetime import datetime
from pytz import timezone
from odoo.http import Response
import json

class Website_Hitung_Zakat_Api (http.Controller):
    @http.route('/list_zakat_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def list_zakat_api_view(self, **get):
        j = request.env['jam.class']
        curr_user = request.env.user;
        zakat_id = get.get('id')

        if not zakat_id :
            zakat_id = "%"
            id_sign = "like"
        else :
            zakat_id = int(zakat_id)
            id_sign = "="

        list_zakats = request.env['ekoziska.zakat'].sudo().search([('id',id_sign,zakat_id),('active','=','1')])
        list_zakat = []
        for zak in list_zakats:
            data = {
                "id": str(zak.id),
                "name": str(zak.name),
                "akad_donasi_id": str(zak.akad_donasi_id.id),
                "akad_donasi_name": str(zak.akad_donasi_id.name),
                "zakat": str(zak.zakat),
                "nilai_nishab": str(zak.nilai_nishab),
                "remark": str(zak.remark),
            }

            list_zakat.append(data);
        return Response(json.dumps(list_zakat))


    @http.route('/hitung_zakat_api', type='http', auth='public', website=True, content = 'noindex' , sitemap=False)
    def hitung_zakat_api_view(self, **get):
        j = request.env['jam.class']
        curr_user = request.env.user;
        zakat_id = get.get('id')

        if not zakat_id :
            zakat_id = "%"
            id_sign = "like"
        else :
            zakat_id = int(zakat_id)
            id_sign = "="

        zakats = request.env['ekoziska.zakat.component'].sudo().search([('zakat_component_id',id_sign,zakat_id),('active','=','1')])
        zakat = []
        for comp in zakats :
            data = {
                "id": str(comp.id),
                "name": str(comp.name),
                "multiplier": str(comp.multiplier),
            }

            zakat.append(data);
        return Response(json.dumps(zakat))

