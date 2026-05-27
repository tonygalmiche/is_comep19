# -*- coding: utf-8 -*-
{
    "name" : "InfoSaône - Module Odoo 19 pour COMEP",
    "version" : "19.0.1.0.1",
    "author" : "InfoSaône / Tony Galmiche",
    "category" : "InfoSaône",
    "description": """
    InfoSaône - Module Odoo 19 pour COMEP
    ===================================================
    InfoSaône - Module Odoo 19 pour COMEP
    """,
    "maintainer": "InfoSaône",
    "website": "https://infosaone.com",
    "license": "AGPL-3",
    "depends" : [
        "base",
    ], 
    "data" : [
    ],
    "installable": True,
    "application": True,
    "assets": {
        "web.assets_backend": [
            "is_comep19/static/src/**/*",
        ],
    },
}
