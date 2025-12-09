
from flask import Flask, render_template, redirect, url_for, flash, request, jsonify
from config import Config
from models import db, User, Product, Category
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, FloatField, TextAreaField, SubmitField, SelectField
from wtforms.validators import DataRequired, Email, EqualTo, Length
from flask_login import LoginManager, login_user, logout_user, current_user, login_required, UserMixin
import os

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

login_manager = LoginManager(app)
login_manager.login_view = 'login'

class UserLogin(UserMixin, User):
    pass

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class RegisterForm(FlaskForm):
    username = StringField('Usuario', validators=[DataRequired(), Length(min=3)])
    email = StringField('Correo', validators=[DataRequired(), Email()])
    password = PasswordField('Contraseña', validators=[DataRequired(), Length(min=6)])
    confirm = PasswordField('Confirmar', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Registrarse')

class LoginForm(FlaskForm):
    email = StringField('Correo', validators=[DataRequired(), Email()])
    password = PasswordField('Contraseña', validators=[DataRequired()])
    submit = SubmitField('Ingresar')

class ProductForm(FlaskForm):
    nombre = StringField('Nombre', validators=[DataRequired()])
    descripcion = TextAreaField('Descripción')
    precio = FloatField('Precio', validators=[DataRequired()])
    categoria = SelectField('Categoría', coerce=int)
    imagen_url = StringField('URL imagen')
    submit = SubmitField('Guardar')

os.makedirs(os.path.join(app.root_path, 'instance'), exist_ok=True)

@app.before_first_request
def create_tables():
    db.create_all()
    if not Category.query.first():
        c1 = Category(name='Camisetas')
        c2 = Category(name='Shorts')
        c3 = Category(name='Calzado')
        db.session.add_all([c1,c2,c3])
        db.session.commit()

@app.route('/')
def index():
    productos = Product.query.order_by(Product.created_at.desc()).limit(6).all()
    return render_template('index.html', productos=productos)

@app.route('/productos')
def productos():
    productos = Product.query.order_by(Product.created_at.desc()).all()
    return render_template('products_list.html', productos=productos)

@app.route('/productos/nuevo', methods=['GET','POST'])
@login_required
def producto_nuevo():
    form = ProductForm()
    form.categoria.choices = [(c.id, c.name) for c in Category.query.all()]
    if form.validate_on_submit():
        p = Product(
            nombre=form.nombre.data,
            descripcion=form.descripcion.data,
            precio=form.precio.data,
            categoria_id=form.categoria.data,
            imagen_url=form.imagen_url.data or '/static/img/default.jpg'
        )
        db.session.add(p)
        db.session.commit()
        flash('Producto agregado', 'success')
        return redirect(url_for('productos'))
    return render_template('product_form.html', form=form, action='Agregar Producto')

@app.route('/productos/<int:id>/editar', methods=['GET','POST'])
@login_required
def producto_editar(id):
    p = Product.query.get_or_404(id)
    form = ProductForm(obj=p)
    form.categoria.choices = [(c.id, c.name) for c in Category.query.all()]
    if form.validate_on_submit():
        p.nombre = form.nombre.data
        p.descripcion = form.descripcion.data
        p.precio = form.precio.data
        p.categoria_id = form.categoria.data
        p.imagen_url = form.imagen_url.data
        db.session.commit()
        flash('Producto actualizado', 'success')
        return redirect(url_for('productos'))
    return render_template('product_form.html', form=form, action='Editar Producto')

@app.route('/productos/<int:id>/eliminar', methods=['POST'])
@login_required
def producto_eliminar(id):
    p = Product.query.get_or_404(id)
    db.session.delete(p)
    db.session.commit()
    flash('Producto eliminado', 'warning')
    return redirect(url_for('productos'))

@app.route('/registro', methods=['GET','POST'])
def registro():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = RegisterForm()
    if form.validate_on_submit():
        if User.query.filter_by(email=form.email.data).first():
            flash('Correo ya registrado', 'danger')
            return redirect(url_for('registro'))
        u = User(username=form.username.data, email=form.email.data)
        u.set_password(form.password.data)
        db.session.add(u)
        db.session.commit()
        flash('Cuenta creada. Inicia sesión.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html', form=form)

@app.route('/login', methods=['GET','POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = LoginForm()
    if form.validate_on_submit():
        u = User.query.filter_by(email=form.email.data).first()
        if u and u.check_password(form.password.data):
            login_user(u)
            flash('Has ingresado correctamente', 'success')
            return redirect(url_for('index'))
        flash('Credenciales inválidas', 'danger')
    return render_template('login.html', form=form)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Sesión cerrada', 'info')
    return redirect(url_for('index'))

@app.route('/api/productos')
def api_productos():
    productos = Product.query.all()
    return jsonify([{
        'id': p.id, 'nombre': p.nombre, 'precio': p.precio, 'categoria': p.categoria.name if p.categoria else None
    } for p in productos])

if __name__ == '__main__':
    app.run(debug=True)
