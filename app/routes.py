from flask import Blueprint, render_template, request, redirect, url_for, flash
from . import db
from .models import Party, Product
from .forms import PartyForm, ProductForm

bp = Blueprint('main', __name__)


@bp.route('/')
def index():
    product_count = Product.query.count()
    party_count = Party.query.count()
    return render_template('index.html', product_count=product_count, party_count=party_count)


# Parties
@bp.route('/parties')
def parties_list():
    parties = Party.query.order_by(Party.created_at.desc()).all()
    return render_template('parties/list.html', parties=parties)


@bp.route('/parties/new', methods=['GET', 'POST'])
def parties_new():
    form = PartyForm(request.form)
    if request.method == 'POST' and form.validate():
        p = Party(
            name=form.name.data,
            phone=form.phone.data,
            email=form.email.data,
            address=form.address.data,
            is_customer=form.is_customer.data,
            is_supplier=form.is_supplier.data,
        )
        db.session.add(p)
        db.session.commit()
        flash('Party created', 'success')
        return redirect(url_for('main.parties_list'))
    return render_template('parties/form.html', form=form)


@bp.route('/parties/<int:party_id>/edit', methods=['GET', 'POST'])
def parties_edit(party_id):
    party = Party.query.get_or_404(party_id)
    form = PartyForm(request.form, obj=party)
    if request.method == 'POST' and form.validate():
        form.populate_obj(party)
        db.session.commit()
        flash('Party updated', 'success')
        return redirect(url_for('main.parties_list'))
    return render_template('parties/form.html', form=form)


@bp.route('/parties/<int:party_id>/delete', methods=['POST'])
def parties_delete(party_id):
    party = Party.query.get_or_404(party_id)
    db.session.delete(party)
    db.session.commit()
    flash('Party deleted', 'info')
    return redirect(url_for('main.parties_list'))


# Products
@bp.route('/products')
def products_list():
    products = Product.query.order_by(Product.created_at.desc()).all()
    return render_template('products/list.html', products=products)


@bp.route('/products/new', methods=['GET', 'POST'])
def products_new():
    form = ProductForm(request.form)
    if request.method == 'POST' and form.validate():
        prod = Product(
            name=form.name.data,
            sku=form.sku.data,
            unit=form.unit.data or 'pcs',
            purchase_price=float(form.purchase_price.data or 0),
            sale_price=float(form.sale_price.data or 0),
            stock=float(form.stock.data or 0),
        )
        db.session.add(prod)
        db.session.commit()
        flash('Product created', 'success')
        return redirect(url_for('main.products_list'))
    return render_template('products/form.html', form=form)


@bp.route('/products/<int:product_id>/edit', methods=['GET', 'POST'])
def products_edit(product_id):
    product = Product.query.get_or_404(product_id)
    form = ProductForm(request.form, obj=product)
    if request.method == 'POST' and form.validate():
        product.name = form.name.data
        product.sku = form.sku.data
        product.unit = form.unit.data or 'pcs'
        product.purchase_price = float(form.purchase_price.data or 0)
        product.sale_price = float(form.sale_price.data or 0)
        product.stock = float(form.stock.data or 0)
        db.session.commit()
        flash('Product updated', 'success')
        return redirect(url_for('main.products_list'))
    return render_template('products/form.html', form=form)


@bp.route('/products/<int:product_id>/delete', methods=['POST'])
def products_delete(product_id):
    product = Product.query.get_or_404(product_id)
    db.session.delete(product)
    db.session.commit()
    flash('Product deleted', 'info')
    return redirect(url_for('main.products_list'))
