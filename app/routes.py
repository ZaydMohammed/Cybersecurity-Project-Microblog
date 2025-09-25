from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, fresh_login_required, current_user
from app.forms import LoginForm, ChangePasswordForm
from app.models import User
from app.extensions import db
import uuid

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return render_template('index.html')

@main_bp.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember.data, fresh=True)
            flash('Login successful.', 'success')
            return redirect(url_for('main.index'))
        flash('Invalid credentials.', 'danger')
    return render_template('login.html', form=form)

@main_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Logged out successfully.', 'info')
    return redirect(url_for('main.index'))

@main_bp.route('/change-password', methods=['GET', 'POST'])
@fresh_login_required
def change_password():
    form = ChangePasswordForm()
    if form.validate_on_submit():
        if not current_user.check_password(form.current_password.data):
            flash('Incorrect current password.', 'danger')
            return render_template('change_password.html', form=form)

        current_user.set_password(form.new_password.data)
        current_user.alternative_id = str(uuid.uuid4())
        db.session.commit()

        logout_user()
        flash('Password changed successfully. Please log in again.', 'info')
        return redirect(url_for('main.login'))

    return render_template('change_password.html', form=form)

@main_bp.route('/reauthenticate', methods=['GET', 'POST'])
@login_required
def reauthenticate():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data):
            login_user(user, fresh=True)
            flash('Re-authentication successful.', 'success')
            return redirect(url_for('main.index'))
        flash('Invalid credentials.', 'danger')
    return render_template('login.html', form=form)
