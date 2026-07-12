from odoo import tools, models, api, fields, _
from datetime import datetime
from pytz import timezone
import time
from odoo.exceptions import Warning, UserError
import requests

class blogpost (models.Model):
	_inherit = 'blog.post'
	_order = 'create_date desc'

	@api.onchange('blog_id')
	def onchange_blog_id(self):
		if self.env.user.wilayah.id :
			return {'domain': {'blog_id': [('id', '=', self.env.user.wilayah.id)]}}
		else :
			return {'domain': {'blog_id': []}}

	def _image_text(self):
		for record in self:
			gbr = record.image_url
			startString = '<p><img src="/'
			endString = '" '
			if gbr :
				mySubString=gbr[gbr.find(startString)+len(startString):gbr.find(endString)]
				record.image_social = 'https://zisindosat.org/'+mySubString;

	blog_id = fields.Many2one('blog.blog', 'Blog', required=True)
	image = fields.Binary('Image Old')
	image_url = fields.Html('Image')
	image_social = fields.Char('Image Social',compute='_image_text')
	description = fields.Text('Description')
	penyaluran_id = fields.Many2one('program.penyaluran', 'Program')
	btn_donasi = fields.Boolean('Tombol Donasi')
	wilayah_id = fields.Many2one('area.penyaluran', 'Wilayah')
	website = fields.Selection([('zisindosat','Zisindosat')], string="Owner")

class blogtotal (models.Model):
	_inherit = 'blog.blog'

	def _compute_blog(self):
		for record in self:
			jml = 0
			blogs = self.env['blog.post'].sudo().search([('active','=','1'),('blog_id','=',record.id),('website_published','=',True)])
			jml = len(blogs);

			record.blog_sum = jml;

	blog_sum = fields.Char('Total Blog',compute='_compute_blog')
	penyaluran_ids = fields.One2many ('area.penyaluran.line', 'blog_id', string='kab/kota', copy=True)
