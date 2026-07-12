from odoo import _, api, fields, models, tools
from odoo.exceptions import except_orm, UserError, Warning
import requests
import urllib
import re
import logging
from odoo import http
import json

_logger = logging.getLogger(__name__)

class GateWaysetup(models.Model):
    _name = "gateway_setup_whatsapp"
    _description = "GateWay Setup"

    name = fields.Char(required=True, string='Name')
    gateway_url = fields.Char(required=True, string='GateWay Url image')
    gateway_url_text = fields.Char(required=True, string='GateWay Url text')
    message = fields.Text('Message')
    mobile = fields.Char('Mobile')
    image = fields.Binary('Image')
    file_name = fields.Char('File Name')
    api_token = fields.Char('Token')
    active = fields.Boolean('Active' ,default=True)

    def send_whatsapp_link(self,sms_rendered_content,rendered_sms_to,rendered_image,rendered_file_name,record_id,model,gateway_url_id):
        sms_rendered_content_msg = sms_rendered_content
        if rendered_sms_to:
            rendered_sms_to = re.sub(r' ', '', rendered_sms_to)
            if '+' in rendered_sms_to:
                rendered_sms_to = rendered_sms_to.replace('+', '')
            if '-' in rendered_sms_to:
                rendered_sms_to = rendered_sms_to.replace('-', '')

            if rendered_sms_to[0] == '0':
                rendered_sms_to = rendered_sms_to.replace('0', '62', 1)
    
            # print("rendered_sms_to",rendered_sms_to)
            rendered_image_msg= 'data:image/png;base64,'+rendered_image

        if rendered_sms_to:
            rendered_token = gateway_url_id.api_token

            # data-raw '{"message": "pagi2 lagi","contacts": [{"phone": "628111011199"}]}'

            if rendered_file_name :
                send_url = gateway_url_id.gateway_url
                # load1 = {"phone":rendered_sms_to,"text":sms_rendered_content_msg,"file":rendered_image_msg,"filename":rendered_file_name,"api_token":rendered_token}
                load1 = {"contacts":[{"phone": rendered_sms_to}],"message":sms_rendered_content_msg,"api_token":rendered_token}
            else :
                send_url = gateway_url_id.gateway_url_text
                # load1 = {"phone":rendered_sms_to,"text":sms_rendered_content_msg,"api_token":rendered_token}
                load1 = {"contacts":[{"phone": rendered_sms_to}],"message":sms_rendered_content_msg,"api_token":rendered_token}


            payload = json.dumps(load1)
            # print('xxxxxxxxxxxxxxxxxxxxxxxxxx',send_url,payload)

            headers = {
              'Content-Type': 'application/json',
              'Accept': 'application/json',
              'Cookie': 'AWSALB=J1UIKWX8sNrlrWLSdc1HDF5ILqWPpFEjPfWv6bo2zrGfrAsaPbphSak+cVCpuYZp41HV/zXLslYLTIJbKg9QQpeLBbnfVbFxJhR7erk4IMIWA0Pu66gj4KmgxNv9; AWSALBCORS=J1UIKWX8sNrlrWLSdc1HDF5ILqWPpFEjPfWv6bo2zrGfrAsaPbphSak+cVCpuYZp41HV/zXLslYLTIJbKg9QQpeLBbnfVbFxJhR7erk4IMIWA0Pu66gj4KmgxNv9',
              'Authorization': rendered_token
            }

            try:
                response = requests.request("POST", send_url, headers=headers, data = payload).text
                # print('response 111111111111111111111111111111111111111',response)
                return response
            except Exception as e:
                return e


    # @api.one
    def whatsapp_test_action(self):
        active_model = 'gateway_setup_whatsapp'
        message = self.env['send_whatsapp'].render_template(self.message, active_model, self.id)
        mobile_no = self.env['send_whatsapp'].render_template(self.mobile, active_model, self.id)
        image = self.env['send_whatsapp'].render_template(self.image, active_model, self.id)
        file_name = self.env['send_whatsapp'].render_template(self.file_name, active_model, self.id)
        response = self.send_whatsapp_link(message, mobile_no, image, file_name, self.id,active_model,self)
        raise Warning(response)
