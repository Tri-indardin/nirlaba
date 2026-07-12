# -*- coding: utf-8 -*-
{
    'name': "ZisIndosat",

    'summary': """
        Zakat Infaq Sodaqoh Indosat
    """,

    'description': """
        Zakat Infaq Sodaqoh Indosat
    """,

    'author': "PT.Permata insan Nusantara",
    'website': "https://zisindosat.org/",

    'category': 'Crowd Founding',
    'version': '1.1',

    'depends':[
                'website',
                'website_blog',
                'contacts',
                'mass_mailing',
                'mail',
                'sale_management',
                'stock',
                'website_slides',
                'website_forum',
                'website_hr_recruitment',
                'backend_theme_v13',
                'theme_treehouse'
            ],


    'data': [
             'security/zis_security.xml',
             'security/ir.model.access.csv',
             'data/metoda_pembayaran_data.xml',
             'data/alokasi_donasi_data.xml',
             'data/cron.xml',
             'sequences/donasi_sequence.xml',
             'views/top_menu.xml',
             'views/akad_donasi_view.xml',
             # # 'views/akad_donasi_rekening_view.xml',
             'views/metoda_pembayaran_view.xml',
             'views/banks_view.xml',
             'views/banks_metoda_step_view.xml',
             'views/account_view.xml',
             'views/zakat_view.xml',
             'views/kurban_view.xml',
             'views/donasi_view.xml',
             'views/reconcile_view.xml',
             'views/donasi_receivable_virtual_account_view.xml',
             'views/donasi_reconcile_view.xml',
             'views/donatur_view.xml',
             'views/users_donatur_view.xml',
             'views/pilar_view.xml',
             
             'views/program_penyaluran_view.xml',
             'views/area_program_penyaluran_view.xml',
             'views/transaksi_payable_program_penyaluran_view.xml',
             'views/transaction_view.xml',
             'views/res_users_view.xml',
             'views/blog_post_view.xml',
             'views/kutipan_ecoziska.xml',
             'views/res_company_view.xml',
             'views/program_quota.xml',
             'views/mail_view.xml',
             'views/send_sms_view.xml',
             'views/sms_view.xml',
             'views/sms_track_view.xml',
             'views/sms_list_view.xml',
             'views/gateway_setup_view.xml',
             'wizard/sms_compose_view.xml',
             'views/donatur_reg_view.xml',
             'views/prospek_view.xml',
             'views/alokasi_donasi_view.xml',

             'views/whatsapp/send_whatsapp_view.xml',
             'views/whatsapp/whatsapp_view.xml',

             'views/whatsapp/whatsapp_track_view.xml',
             'views/whatsapp/gateway_setup_whatsapp_view.xml',
             
             # 'views/whatsapp/wizard/whatsapp_compose_view.xml',

             'views/giftdata/gateway_setup_giftdata_view.xml',
             'views/giftdata/giftdata_track_view.xml',
             'views/forum_view.xml',

             'views/templates.xml',
             'views/homepage.xml',
             'views/website_program_pilar.xml',
             'views/website_program.xml',
             'views/website_blog_view.xml',
             'views/website_menu.xml',
             'views/website_donasi_view.xml',
             'views/website_donasi_pop_view.xml',
             # 'views/website_qurban_view.xml',
             'views/website_donasi_sukses_view.xml',
             'views/website_donasi_batal_view.xml',
             'views/website_hitung_nilai_zakat_view.xml',
             'views/website_hitung_nilai_zakat_pop_view.xml',
             'views/website_hitung_nilai_zakat_matahatimu_view.xml',
             'views/website_donatur.xml',
             'views/website_bank.xml',
             # 'views/website_forum_view.xml',
             # 'views/website_qurban.xml',
             'views/website_pendaftaran_donatur.xml',
             'views/website_anggota.xml',
             'views/website_qurban_tabungan_view.xml',
             'views/website_tabungan_qurban_konfirmasi_view.xml',
             'views/website_my_tabungan.xml',
             # 'views/website_slide_view.xml',

             'views/backend.xml',


    ],
    "external_dependencies": {
        "python": [
            'cryptography'
        ],
    },
    'qweb': [
        # "static/src/xml/base.xml",
    ],
    'sequence': 1,
    'application': True,
    'installable': True,
}
