# -*- coding: utf-8 -*-

from odoo import fields, models, api

class Company(models.Model):
    _inherit = "res.company"
    
    website_page_visit_count = fields.Integer(string='Website Page Visits', help='Number of page views for your website.')
    beasiswa_show = fields.Boolean(string="Show Beasiswa")
    qurban_show = fields.Boolean(string="Show Qurban")
    hellobar_show = fields.Boolean(string="Show Hellobar")
    whatsapp = fields.Char(string="Whatsapp")

    tv_url = fields.Char(string="URL TV")
    home_report_text = fields.Char(string="Home Report Text")
    home_report_attach_url = fields.Char(string="URL Attachment")
    home_report_video_url = fields.Char(string="URL Video")
    video_url = fields.Char(string="Video URL")

    @api.onchange ('home_report_video_url')
    def _def_video(self):
        for record in self:
            if record.home_report_video_url:
                video_url = record.home_report_video_url
                video_url = video_url.replace('https://youtu.be/','')
                record.video_url = video_url


class Kutipan(models.Model):
    _name = 'kutipan'
    _description = 'kutipan'

    name = fields.Char(string="Sumber", index=True)
    kutipan = fields.Text(string="Kutipan")
