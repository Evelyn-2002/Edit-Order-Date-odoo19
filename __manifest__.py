{
    'name': 'Edit Order Date Permission',
    'version': '19.0.1.0.0',
    'category': 'Sales',
    'summary': 'Control permission for editing order date',
    'description': """
        Add Extra Right "Edit Order Date" to control date_order field editing.
    """,
    'depends': ['sale', 'base'],
    'data': [
        'security/security.xml',
        'views/sale_order_view.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}