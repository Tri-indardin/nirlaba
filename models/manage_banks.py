from odoo import tools, models, api, fields, _

class Bank_Metoda_Bayar(models.Model):
    _name='bank.metoda'
    _description='metoda bayar bank'
    _rec_name = 'metoda_bayar'
    _order = 'id,bank_id asc'

    bank_id = fields.Many2one('res.bank', string='Bank')
    metoda_id = fields.Many2one(related='bank_id.metoda_id', string='Metoda Pembayaran' ,store=True)
    bank_logo = fields.Binary(related='bank_id.logo', string='Logo')
    image = fields.Html(string='Image')
    metoda_bayar = fields.Char(string="Metoda Bayar", index=True)
    diskripsi = fields.Html(string="Diskripsi")


