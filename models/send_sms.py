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
class SendSMS(models.Model):
    _name = "send_sms"
    _description = "Send SMS"

    name = fields.Char(required=True, string='Name')
    gateway_id = fields.Many2one('gateway_setup',required=True,string='SMS Gateway')
    model_id = fields.Many2one('ir.model', string='Applies to', help="The kind of document with with this template can be used")
    sms_to = fields.Char(string='To (Mobile)', help="To mobile number (placeholders may be used here)")
    sms_html = fields.Text('Body')
    ref_ir_act_window = fields.Many2one('ir.actions.act_window', 'Sidebar action', readonly=True, copy=False,help="Sidebar action to make this template available on records " "of the related document model")
    ref_ir_value = fields.Many2one('ir.values', 'Sidebar Button', readonly=True, copy=False, help="Sidebar button to open the sidebar action")
    record = fields.Integer(string='Record', compute='_compute_record')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('sent', 'Sent'),
    ], string='Status', readonly=True, copy=False, index=True, track_visibility='onchange', default='draft')

    sms_domain_coloum = fields.Char(string='Domain', default='')
    sms_function = fields.Selection([
        ('not ilike', 'not ilike'),
        ('ilike', 'ilike'),
        ('=', '='),
        ('!=', '!='),
    ])
    sms_domain = fields.Char(string='Domain', oldname='domain', default='')

    

    @api.onchange ('model_id')
    def _compute_record(self):
        num = 0;
        for row in self :
            if row.model_id :
                models = row.model_id.model
                coloum = row.sms_to
                sms_domain_coloum = row.sms_domain_coloum
                sms_function = row.sms_function
                sms_domain = row.sms_domain

                if row.sms_domain_coloum and row.sms_function and row.sms_domain :
                    domains = [(row.sms_domain_coloum,row.sms_function,row.sms_domain)]
                else :
                    domains = []

                # model_l = row.env[models].sudo().search(domains)
                model_l = row.env[models].sudo().read_group(domain=domains, fields=[coloum], groupby=coloum)
                num = len(model_l)
                row.record = int(num)

    # @api.one
    def action_send_sms(self, record_id):
        model_id = self.model_id.model
        coloum = self.sms_to
        sms_domain_coloum = self.sms_domain_coloum
        sms_function = self.sms_function
        sms_domain = self.sms_domain

        if self.sms_domain_coloum and self.sms_function and self.sms_domain :
            domains = [(self.sms_domain_coloum,self.sms_function,self.sms_domain)]
        else :
            domains = []

        # tables = self.env[model_id].sudo().search(domains)
        tables = self.env[model_id].sudo().read_group(domain=domains, fields=[coloum], groupby=coloum)
        for row in tables :
            notlp = row[coloum]
            record_ids = record_id['params']['action']

            sms_rendered_content = self.env['send_sms'].render_template(self.sms_html, self.model_id.model, record_ids)
            self.send_sms_link(sms_rendered_content,notlp,record_ids,self.model_id.model,self.gateway_id)

        self.state = 'sent'

    # @api.one
    def action_draft(self):
        self.state = 'draft'

    def send_sms_link(self,sms_rendered_content,rendered_sms_to,record_id,model,gateway_url_id):
        sms_rendered_contents = sms_rendered_content.encode('ascii', 'ignore')
        sms_rendered_content_msg = urllib.parse.quote_plus(sms_rendered_contents)
        if rendered_sms_to:
            rendered_sms_to = re.sub(r' ', '', rendered_sms_to)
            if '+' in rendered_sms_to:
                rendered_sms_to = rendered_sms_to.replace('+', '')
            if '-' in rendered_sms_to:
                rendered_sms_to = rendered_sms_to.replace('-', '')

        if rendered_sms_to:
            send_url = gateway_url_id.gateway_url
            send_link = send_url.replace('{mobile}',rendered_sms_to).replace('{message}',sms_rendered_content_msg)
            response = requests.request("GET", url = send_link).text
            self.env['sms_track'].sms_track_create(record_id, sms_rendered_content, rendered_sms_to, response, model, gateway_url_id.id )
            if model != 'gateway_setup':
                self.env['mail.message'].create({
                'author_id': http.request.env.user.partner_id.id,
                'date': datetime.datetime.today().strftime('%Y-%m-%d %H:%M:%S'),
                'model': model,
                # 'res_id': record_id,
                'message_type': 'email',
                'body': '<b>SMS: </b>'+sms_rendered_content,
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
