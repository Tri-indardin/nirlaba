import logging
from odoo import http
from odoo.http import request, serialize_exception as _serialize_exception, content_disposition
from odoo import api, fields, models, tools, _
import datetime
from werkzeug import urls
import functools
import urllib
import requests
import re
import json

_logger = logging.getLogger(__name__)
try:
    from jinja2.sandbox import SandboxedEnvironment
    mako_template_env = SandboxedEnvironment(
        block_start_string="<%",
        block_end_string="%>",
        variable_start_string="${",
        variable_end_string="}",
        comment_start_string="<%doc>",
        comment_end_string="</%doc>",
        line_statement_prefix="%",
        line_comment_prefix="##",
        trim_blocks=True,               # do not output newline after blocks
        autoescape=True,                # XML/HTML automatic escaping
    )
    mako_template_env.globals.update({
        'str': str,
        'quote': urls.url_quote,
        'urlencode': urls.url_encode,
        'datetime': datetime,
        'len': len,
        'abs': abs,
        'min': min,
        'max': max,
        'sum': sum,
        'filter': filter,
        'reduce': functools.reduce,
        'map': map,
        'round': round,

        'relativedelta': lambda *a, **kw : relativedelta.relativedelta(*a, **kw),
    })
except ImportError:
    _logger.warning("jinja2 not available, templating features will not work!")
class SendWHATSAPP(models.Model):
    _name = "send_whatsapp"
    _description = "Send WHATSAPP"

    name = fields.Char(required=True, string='Name')
    gateway_id = fields.Many2one('gateway_setup_whatsapp',required=True,string='Whatsapp Gateway')
    model_id = fields.Many2one('ir.model', string='Applies to', help="The kind of document with with this template can be used")
    whatsapp_to = fields.Char(string='To (Mobile)', default='phone', help="To mobile number (placeholders may be used here)")
    whatsapp_html = fields.Text('Message')
    image = fields.Binary('Image')
    file_name = fields.Char('File Name')
    ref_ir_act_window = fields.Many2one('ir.actions.act_window', 'Sidebar action', readonly=True, copy=False,help="Sidebar action to make this template available on records " "of the related document model")
    ref_ir_value = fields.Many2one('ir.values', 'Sidebar Button', readonly=True, copy=False, help="Sidebar button to open the sidebar action")
    record = fields.Integer(string='Record', compute='_compute_record')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('sent', 'Sent'),
    ], string='Status', readonly=True, copy=False, index=True, track_visibility='onchange', default='draft')

    whatsapp_domain_coloum = fields.Char(string='Domain', default='')
    whatsapp_function = fields.Selection([
        ('not ilike', 'not ilike'),
        ('ilike', 'ilike'),
        ('=', '='),
        ('!=', '!='),
    ])
    whatsapp_domain = fields.Char(string='Domain', oldname='domain', default='')
    limit = fields.Integer(string='Limit Record', default='')

    

    @api.onchange ('model_id')
    def _compute_record(self):
        num = 0;
        for row in self :
            if row.model_id :
                models = row.model_id.model
                coloum = row.whatsapp_to
                whatsapp_domain_coloum = row.whatsapp_domain_coloum
                whatsapp_function = row.whatsapp_function
                whatsapp_domain = row.whatsapp_domain
                limit = row.limit

                if row.whatsapp_domain_coloum and row.whatsapp_function and row.whatsapp_domain :
                    domains = [(row.whatsapp_domain_coloum,row.whatsapp_function,row.whatsapp_domain)]
                else :
                    domains = []

                # model_l = row.env[models].sudo().search(domains)
                model_l = row.env[models].sudo().read_group(domain=domains, fields=[coloum], groupby=coloum, limit=limit)
                num = len(model_l)
                row.record = int(num)

    # @api.one
    def action_send_whatsapp(self, record_id):
        model_id = self.model_id.model
        coloum = self.whatsapp_to
        image = str(self.image)
        file_name = self.file_name
        whatsapp_domain_coloum = self.whatsapp_domain_coloum
        whatsapp_function = self.whatsapp_function
        whatsapp_domain = self.whatsapp_domain
        limit = self.limit

        if self.whatsapp_domain_coloum and self.whatsapp_function and self.whatsapp_domain :
            domains = [(self.whatsapp_domain_coloum,self.whatsapp_function,self.whatsapp_domain)]
        else :
            domains = []

        # tables = self.env[model_id].sudo().search(domains)
        tables = self.env[model_id].sudo().read_group(domain=domains, fields=[coloum], groupby=coloum, limit=limit)
        for row in tables :
            notlp = row[coloum]
            record_ids = record_id['params']['action']

            whatsapp_rendered_content = self.env['send_whatsapp'].render_template(self.whatsapp_html, self.model_id.model, record_ids)
            image = self.env['send_whatsapp'].render_template(self.image, self.model_id.model, record_ids)
            self.send_whatsapp_link(whatsapp_rendered_content,notlp,image,file_name,record_ids,self.model_id.model,self.gateway_id)

        self.state = 'sent'

    # @api.one
    def action_draft(self):
        self.state = 'draft'

    def send_whatsapp_link(self,whatsapp_rendered_content,rendered_whatsapp_to,rendered_image,rendered_file_name,record_id,model,gateway_url_id):
        whatsapp_rendered_content_msg = whatsapp_rendered_content
        if rendered_whatsapp_to:
            rendered_whatsapp_to = re.sub(r' ', '', rendered_whatsapp_to)
            if '+' in rendered_whatsapp_to:
                rendered_whatsapp_to = rendered_whatsapp_to.replace('+', '')
            if '-' in rendered_whatsapp_to:
                rendered_whatsapp_to = rendered_whatsapp_to.replace('-', '')

            if rendered_whatsapp_to[0] == '0':
                rendered_whatsapp_to = rendered_whatsapp_to.replace('0', '62', 1)

            rendered_image_msg= 'data:image/png;base64,'+rendered_image


        if rendered_whatsapp_to:
            rendered_token = gateway_url_id.api_token

            if rendered_file_name :
                send_url = gateway_url_id.gateway_url
                load1 = {"phone":rendered_whatsapp_to,"text":whatsapp_rendered_content_msg,"file":rendered_image_msg,"filename":rendered_file_name,"api_token":rendered_token}
            else :
                send_url = gateway_url_id.gateway_url_text
                load1 = {"phone":rendered_whatsapp_to,"text":whatsapp_rendered_content_msg,"api_token":rendered_token}

            payload = json.dumps(load1)

            headers = {
              'Content-Type': 'application/json',
              'Accept': 'application/json',
              'Cookie': 'AWSALB=J1UIKWX8sNrlrWLSdc1HDF5ILqWPpFEjPfWv6bo2zrGfrAsaPbphSak+cVCpuYZp41HV/zXLslYLTIJbKg9QQpeLBbnfVbFxJhR7erk4IMIWA0Pu66gj4KmgxNv9; AWSALBCORS=J1UIKWX8sNrlrWLSdc1HDF5ILqWPpFEjPfWv6bo2zrGfrAsaPbphSak+cVCpuYZp41HV/zXLslYLTIJbKg9QQpeLBbnfVbFxJhR7erk4IMIWA0Pu66gj4KmgxNv9',
              'Authorization': rendered_token
            }
            
            response = requests.request("POST", send_url, headers=headers, data = payload).text

            self.env['whatsapp_track'].whatsapp_track_create(record_id, whatsapp_rendered_content, rendered_whatsapp_to, response, model, gateway_url_id.id )
            if model != 'gateway_setup_whatsapp':
                self.env['mail.message'].create({
                'author_id': http.request.env.user.partner_id.id,
                'date': datetime.datetime.today().strftime('%Y-%m-%d %H:%M:%S'),
                'model': model,
                # 'res_id': record_id,
                'message_type': 'email',
                'body': '<b>whatsapp: </b>'+whatsapp_rendered_content,
                })
            return response


    def render_template(self, template, model, res_id):
        template = mako_template_env.from_string(tools.ustr(template))
        user = self.env.user
        record = self.env[model].browse(res_id)

        variables = {
            'user': user
        }
        variables['object'] = record
        try:
            render_result = template.render(variables)
        except Exception:
            _logger.error("Failed to render template %r using values %r" % (template, variables))
            render_result = u""
        if render_result == u"False":
            render_result = u""

        return render_result
