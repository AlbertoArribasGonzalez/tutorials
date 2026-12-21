{
    'name': 'Real Estate',
    'version': '1.0',
    'category': 'Real Estate/Brokerage',
    'summary': 'Manage real estate properties, offers and agents',
    'author': 'Alberto',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/estate_security.xml',
        'security/ir.access.csv',
        'data/estate.property.type.csv',
        'views/estate_property_offer_views.xml',
        'views/estate_property_views.xml',
        'views/estate_property_type_views.xml',
        'views/estate_property_tag_views.xml',
        'views/res_users_views.xml',
        'views/estate_menus.xml',
    ],
    'demo': [
        'demo/estate_property_demo.xml',
    ],
    'application': True,
}