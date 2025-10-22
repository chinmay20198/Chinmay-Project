from wtforms import Form, StringField, DecimalField, IntegerField, BooleanField, TextAreaField, validators


class PartyForm(Form):
    name = StringField('Name', [validators.InputRequired(), validators.Length(max=120)])
    phone = StringField('Phone', [validators.Optional(), validators.Length(max=20)])
    email = StringField('Email', [validators.Optional(), validators.Length(max=120)])
    address = TextAreaField('Address', [validators.Optional()])
    is_customer = BooleanField('Customer', default=True)
    is_supplier = BooleanField('Supplier', default=False)


class ProductForm(Form):
    name = StringField('Name', [validators.InputRequired(), validators.Length(max=120)])
    sku = StringField('SKU', [validators.Optional(), validators.Length(max=64)])
    unit = StringField('Unit', [validators.Optional(), validators.Length(max=20)])
    purchase_price = DecimalField('Purchase Price', places=2, rounding=None, default=0)
    sale_price = DecimalField('Sale Price', places=2, rounding=None, default=0)
    stock = DecimalField('Opening Stock', places=2, rounding=None, default=0)
