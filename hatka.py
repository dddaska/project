import os
import re
import hashlib
import secrets
from io import BytesIO
from datetime import datetime, date, timedelta

os.environ['KIVY_NO_ARGS'] = '1'
from kivy.config import Config
Config.set('graphics', 'width', 1280)
Config.set('graphics', 'height', 800)
Config.set('kivy', 'log_level', 'warning')
Config.set('input', 'mouse', 'mouse,disable_multitouch')

from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.spinner import Spinner
from kivy.uix.togglebutton import ToggleButton
from kivy.uix.slider import Slider
from kivy.uix.checkbox import CheckBox
from kivy.metrics import dp
from kivy.core.window import Window
from kivy.graphics import Color, RoundedRectangle, Ellipse
from kivy.uix.image import AsyncImage
from kivy.core.image import Image as CoreImage

from sqlalchemy import create_engine, Column, Integer, String, Float, Date, Text, Enum, ForeignKey, LargeBinary, select, and_, or_
from sqlalchemy.orm import declarative_base, sessionmaker
import pymysql

THEME = {
    'bg': '#E8F4FD',
    'surface': '#FFFFFF',
    'primary': '#2196F3',
    'primary_dark': '#1976D2',
    'text': '#263238',
    'text_sec': '#546E7A',
    'border': '#B0BEC5',
    'success': '#4CAF50',
    'danger': '#F44336',
    'warning': '#FF9800',
    'radius': 12
}

engine = create_engine(
    'mysql+pymysql://user1:123@localhost/hatka',
    echo=False,
    pool_pre_ping=True
)
Session = sessionmaker(bind=engine)
session = Session()
Base = declarative_base()

class Student(Base):
    __tablename__ = 'Student'
    id = Column(Integer, primary_key=True, autoincrement=True)
    full_name = Column(String(100), nullable=False)
    phone_number = Column(String(20), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    activity_status = Column(String(20), default='active')
    registration_date = Column(Date, nullable=False, default=date.today)
    birth_date = Column(Date)
    city = Column(String(100), default='Сыктывкар')
    avatar = Column(LargeBinary)
    university = Column(String(255))
    university_course = Column(String(50))
    patronymic = Column(String(100))

class Landlord(Base):
    __tablename__ = 'Landlord'
    id = Column(Integer, primary_key=True, autoincrement=True)
    full_name = Column(String(50))
    phone_number = Column(String(15))
    email = Column(String(50), unique=True)
    password_hash = Column(String(255), nullable=False)
    activity_status = Column(String(20), default='active')
    registration_date = Column(Date, nullable=False, default=date.today)
    birth_date = Column(Date)
    city = Column(String(100), default='Сыктывкар')
    years_on_site = Column(Integer, default=1)
    rating = Column(Float)
    patronymic = Column(String(100))

class Lawyer(Base):
    __tablename__ = 'Lawyer'
    id = Column(Integer, primary_key=True, autoincrement=True)
    full_name = Column(String(100), nullable=False)
    phone_number = Column(String(50))
    email = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    activity_status = Column(Integer, nullable=False)
    license_number = Column(String(100), nullable=False)
    registration_date = Column(Date, nullable=False, default=date.today)
    birth_date = Column(Date)
    city = Column(String(100), default='Сыктывкар')
    experience_years = Column(Integer, default=1)
    lawyer_rating = Column(Float, default=0.0)
    patronymic = Column(String(100))

class Housing(Base):
    __tablename__ = 'Housing'
    id = Column(Integer, primary_key=True, autoincrement=True)
    address = Column(String(255), nullable=False)
    status = Column(String(20), default='available')
    photo = Column(LargeBinary)
    price_per_month = Column(Float, nullable=False)
    conveniences = Column(String(255))
    description = Column(Text)
    housing_area = Column(Float)
    type_of_housing = Column(String(20))
    landlord_id = Column(Integer, ForeignKey('Landlord.id'), nullable=False)
    photos_uploaded = Column(Integer, default=0)
    rating = Column(Float, default=0.0)
    distance_to_university = Column(Integer, default=0)
    floor = Column(Integer, default=1)
    total_floors = Column(Integer, default=9)

class RentalApplication(Base):
    __tablename__ = 'Rental application'
    id = Column(Integer, primary_key=True, autoincrement=True)
    desired_arrival_date = Column(Date, nullable=False)
    desired_departure_date = Column(Date, nullable=False)
    date_of_submission = Column(Date, nullable=False, default=date.today)
    messages_to_the_landlord = Column(Text)
    status = Column(String(20), default='pending')
    rental_months = Column(Integer)
    id_housing = Column(Integer, ForeignKey('Housing.id'))
    id_student = Column(Integer, ForeignKey('Student.id'))
    student_name = Column(String(255))
    student_surname = Column(String(255))
    student_patronymic = Column(String(255))
    student_birth_date = Column(Date)
    student_university = Column(String(255))
    student_course = Column(String(50))
    agreed_to_processing = Column(Integer, default=0)

class LeaseAgreement(Base):
    __tablename__ = 'Lease agreement'
    id = Column(Integer, primary_key=True, autoincrement=True)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    status = Column(String(20), default='pending')
    date_of_signing = Column(Date, nullable=False)
    monthly_fee = Column(Float, nullable=False)
    agreement_file_url = Column(String(255))

class Payment(Base):
    __tablename__ = 'Payments'
    id = Column(Integer, primary_key=True, autoincrement=True)
    id_student = Column(Integer, ForeignKey('Student.id'), nullable=False)
    id_housing = Column(Integer, ForeignKey('Housing.id'))
    amount = Column(Float, nullable=False)
    payment_date = Column(Date, nullable=False)
    status = Column(String(20), default='completed')
    description = Column(String(255))

class Favorite(Base):
    __tablename__ = 'Favorite'
    id_student = Column(Integer, ForeignKey('Student.id'), primary_key=True)
    id_housing = Column(Integer, ForeignKey('Housing.id'), primary_key=True)

def hex_to_rgba(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16) / 255.0 for i in (0, 2, 4)) + (1.0,)

def generate_password_hash(password):
    salt = secrets.token_hex(16)
    return f"{salt}${hashlib.sha256((salt + password).encode()).hexdigest()}"

def check_password_hash(stored_hash, password):
    try:
        salt, hash_value = stored_hash.split('$')
        return hashlib.sha256((salt + password).encode()).hexdigest() == hash_value
    except:
        return False

def create_btn(text, bg=THEME['primary'], tc='#FFFFFF', w=None, h=dp(44), fs=dp(14), bold=True):
    bg_color = hex_to_rgba(bg) if isinstance(bg, str) else bg
    tc_color = hex_to_rgba(tc) if isinstance(tc, str) else tc
    btn = Button(text=text, size_hint=(None, None), width=w, height=h, font_size=fs, bold=bold,
        color=tc_color, background_color=(0,0,0,0), background_normal='', border=(0,0,0,0))
    with btn.canvas.before:
        Color(*bg_color)
        btn.rect = RoundedRectangle(pos=btn.pos, size=btn.size, radius=[THEME['radius']])
    def update_rect(instance, *args):
        if hasattr(instance, 'rect'):
            instance.rect.pos = instance.pos
            instance.rect.size = instance.size
    btn.bind(pos=update_rect, size=update_rect)
    update_rect(btn)
    return btn

def create_input(hint='', multi=False, h=dp(48)):
    inp = TextInput(hint_text=hint, multiline=multi, height=h, size_hint_y=None, font_size=dp(14),
        padding=[dp(12), 0], background_color=(0,0,0,0), background_normal='', border=(0,0,0,0),
        foreground_color=THEME['text'], hint_text_color=THEME['text_sec'])
    box = BoxLayout(size_hint_y=None, height=h, padding=[1, 1])
    with box.canvas.before:
        Color(0.69, 0.74, 0.77, 1)
        box.rect = RoundedRectangle(pos=box.pos, size=box.size, radius=[THEME['radius']])
    box.bind(pos=lambda i, v: setattr(box.rect, 'pos', v), size=lambda i, v: setattr(box.rect, 'size', v))
    box.add_widget(inp)
    return box, inp

def show_msg(title, text, color=THEME['primary']):
    c = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(10))
    c.add_widget(Label(text=text, color=color, halign='center', text_size=(dp(300), None)))
    btn = create_btn('Закрыть', bg=THEME['surface'], tc=color, w=dp(120), h=dp(36))
    p = Popup(title=title, content=c, size_hint=(0.6, 0.35), background_color=THEME['surface'], border=(THEME['radius'],)*4)
    btn.bind(on_press=lambda x: p.dismiss())
    c.add_widget(btn)
    p.open()

def create_white_card():
    card = BoxLayout(orientation='vertical', padding=dp(16), spacing=dp(10))
    with card.canvas.before:
        Color(1, 1, 1, 1)
        card.rect = RoundedRectangle(pos=card.pos, size=card.size, radius=[THEME['radius']])
    card.bind(pos=lambda i, v: setattr(card.rect, 'pos', v), size=lambda i, v: setattr(card.rect, 'size', v))
    return card

def create_stars(rating):
    if rating is None:
        rating = 0
    full = int(rating)
    half = 1 if rating - full >= 0.5 else 0
    return '★' * full + ('☆' if half else '') + '☆' * (5 - full - half) + f' {rating}'

def create_image_widget(photo_data, width=None, height=None):
    if not photo_data:
        return None
    try:
        img_data = BytesIO(photo_data)
        core_img = CoreImage(img_data, ext='jpg')
        img_widget = AsyncImage(texture=core_img.texture, nocache=True)
        if width:
            img_widget.size_hint_x = None
            img_widget.width = width
            img_widget.size_hint_y = None
            img_widget.height = width * 0.75
        if height:
            img_widget.size_hint_y = None
            img_widget.height = height
            img_widget.size_hint_x = None
            img_widget.width = height * 1.33
        return img_widget
    except:
        return None

def create_top_nav(title):
    top = BoxLayout(size_hint_y=None, height=dp(60), padding=[dp(20), dp(10)], spacing=dp(10))
    home_btn = create_btn('Главная', bg=THEME['surface'], tc=THEME['primary'], w=dp(100), h=dp(40))
    home_btn.bind(on_press=lambda x: setattr(App.get_running_app().root, 'current', 'home'))
    top.add_widget(home_btn)
    top.add_widget(Label(text=title, font_size=dp(20), bold=True, color=THEME['primary']))
    top.add_widget(BoxLayout())
    profile_btn = create_btn('Профиль', w=dp(100), h=dp(40))
    def go_profile(x):
        sm = App.get_running_app().root
        if sm.has_screen('profile'):
            sm.get_screen('profile').load_profile()
            setattr(sm, 'current', 'profile')
    profile_btn.bind(on_press=go_profile)
    top.add_widget(profile_btn)
    return top

class CalendarPopup(Popup):
    def __init__(self, callback, **kwargs):
        super().__init__(**kwargs)
        self.callback = callback
        self.title = "Выберите дату"
        self.size_hint = (0.7, 0.7)
        self.background_color = (1, 1, 1, 1)          # белый фон окна
        self.current_date = date.today()
        self.selected_date = None

        # Основной контейнер с белым фоном
        layout = BoxLayout(orientation='vertical', padding=dp(10), spacing=dp(5))
        with layout.canvas.before:
            Color(1, 1, 1, 1)
            layout.rect = RoundedRectangle(pos=layout.pos, size=layout.size, radius=[THEME['radius']])
        layout.bind(pos=lambda i, v: setattr(layout.rect, 'pos', v),
                    size=lambda i, v: setattr(layout.rect, 'size', v))

        # Навигация (месяц/год)
        nav = BoxLayout(size_hint_y=None, height=dp(40))
        prev_btn = create_btn('<', w=dp(40), h=dp(40))
        prev_btn.bind(on_press=lambda x: self.change_month(-1))
        self.month_label = Label(text='', font_size=dp(18), bold=True, color=THEME['text'])
        next_btn = create_btn('>', w=dp(40), h=dp(40))
        next_btn.bind(on_press=lambda x: self.change_month(1))
        nav.add_widget(prev_btn)
        nav.add_widget(self.month_label)
        nav.add_widget(next_btn)
        layout.add_widget(nav)

        # Заголовки дней недели
        days_header = GridLayout(cols=7, size_hint_y=None, height=dp(30))
        for day in ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс']:
            days_header.add_widget(Label(text=day, bold=True, font_size=dp(14), color=THEME['text_sec']))
        layout.add_widget(days_header)

        # Сетка дней
        self.days_grid = GridLayout(cols=7, size_hint_y=None)
        self.days_grid.bind(minimum_height=self.days_grid.setter('height'))
        layout.add_widget(self.days_grid)

        # Кнопки внизу
        btns = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(10))
        cancel_btn = create_btn('Отмена', bg=THEME['surface'], tc=THEME['text'], w=dp(100))
        cancel_btn.bind(on_press=lambda x: self.dismiss())
        today_btn = create_btn('Сегодня', w=dp(100))
        today_btn.bind(on_press=lambda x: self.select_today())
        ok_btn = create_btn('OK', w=dp(100))
        ok_btn.bind(on_press=lambda x: self.confirm())
        btns.add_widget(cancel_btn)
        btns.add_widget(today_btn)
        btns.add_widget(ok_btn)
        layout.add_widget(btns)

        self.content = layout
        self.update_calendar()

    def change_month(self, delta):
        year = self.current_date.year
        month = self.current_date.month + delta
        if month > 12:
            year += 1
            month = 1
        elif month < 1:
            year -= 1
            month = 12
        self.current_date = date(year, month, 1)
        self.update_calendar()

    def update_calendar(self):
        months = ['Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь',
                  'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь']
        self.month_label.text = f"{months[self.current_date.month - 1]} {self.current_date.year}"
        self.days_grid.clear_widgets()

        first_day = date(self.current_date.year, self.current_date.month, 1)
        if self.current_date.month == 12:
            next_month = date(self.current_date.year + 1, 1, 1)
        else:
            next_month = date(self.current_date.year, self.current_date.month + 1, 1)
        days_in_month = (next_month - first_day).days
        start_offset = first_day.weekday()  # 0 = понедельник

        for i in range(42):
            day_num = i - start_offset + 1
            btn = Button(text='', size_hint_y=None, height=dp(44),
                         background_color=(0, 0, 0, 0), color=THEME['text'],
                         font_size=dp(16), bold=True)
            if 1 <= day_num <= days_in_month:
                btn.text = str(day_num)
                btn.bind(on_press=lambda x, d=day_num: self.select_day(d, x))
            self.days_grid.add_widget(btn)

    def select_day(self, day, btn):
        self.selected_date = date(self.current_date.year, self.current_date.month, day)
        # Сбрасываем выделение со всех кнопок
        for child in self.days_grid.children:
            child.background_color = (0, 0, 0, 0)
            child.color = THEME['text']          # тёмный текст на белом фоне
        # Выделяем выбранную
        btn.background_color = hex_to_rgba(THEME['primary'])
        btn.color = (1, 1, 1, 1)                # белый текст на синем фоне

    def select_today(self):
        self.current_date = date.today()
        self.update_calendar()
        # Автоматически выделяем сегодняшний день, если он виден
        today = date.today()
        if today.month == self.current_date.month and today.year == self.current_date.year:
            for child in self.days_grid.children:
                if child.text == str(today.day):
                    self.select_day(today.day, child)
                    break
        self.selected_date = date.today()

    def confirm(self):
        if self.selected_date:
            self.callback(self.selected_date)
        self.dismiss()

class RoleSelectScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'role_select'
        layout = BoxLayout(orientation='vertical', padding=dp(40), spacing=dp(20))
        layout.add_widget(BoxLayout(size_hint_y=None, height=dp(40)))
        layout.add_widget(Label(text='Хатка', font_size=dp(48), bold=True, color=THEME['primary'], 
                               halign='center', size_hint_y=None, height=dp(60)))
        layout.add_widget(Label(text='Выберите роль для входа', font_size=dp(18), 
                               color=THEME['text_sec'], halign='center', size_hint_y=None, height=dp(30)))
        layout.add_widget(BoxLayout())
        for title, role, color in [('Студент', 'student', '#4CAF50'), 
                                   ('Арендодатель', 'landlord', '#FF9800'), 
                                   ('Юрист', 'lawyer', '#9C27B0')]:
            btn = create_btn(title, bg=color, w=dp(300), h=dp(60), fs=dp(18))
            btn.bind(on_press=lambda x, r=role: self.go_to_login(r))
            layout.add_widget(btn)
        self.add_widget(layout)
    
    def go_to_login(self, role):
        self.manager.get_screen('login').selected_role = role
        setattr(self.manager, 'current', 'login')

class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'login'
        self.selected_role = 'student'
        main = BoxLayout(orientation='horizontal', spacing=dp(20), padding=dp(30))
        
        left = BoxLayout(orientation='vertical', size_hint_x=0.3, spacing=dp(12), padding=dp(20))
        left.add_widget(Label(text='Вход', font_size=dp(24), bold=True, color=THEME['primary'], 
                             size_hint_y=None, height=dp(40)))
        email_box, self.email = create_input('Email')
        pass_box, self.password = create_input('Пароль')
        left.add_widget(email_box)
        left.add_widget(pass_box)
        next_btn = create_btn('Далее', w=dp(200), h=dp(50), fs=dp(16))
        next_btn.bind(on_press=self.do_login)
        left.add_widget(next_btn)
        main.add_widget(left)
        
        center = BoxLayout(orientation='vertical', size_hint_x=0.4)
        house_logo = Label(text='Х', font_size=dp(80), halign='center', valign='middle', color=THEME['primary'], bold=True)
        center.add_widget(house_logo)
        main.add_widget(center)
        
        right_scroll = ScrollView(size_hint_x=0.3)
        right = BoxLayout(orientation='vertical', spacing=dp(8), padding=dp(15), size_hint_y=None)
        right.bind(minimum_height=right.setter('height'))
        right.add_widget(Label(text='Регистрация', font_size=dp(20), bold=True, color=THEME['primary'], 
                              size_hint_y=None, height=dp(30)))
        self.reg_fields = {}
        for hint, key in [('Email *', 'email'), ('Пароль *', 'password'), 
                          ('Подтверждение пароля *', 'password_confirm'),
                          ('Имя *', 'name'), ('Фамилия *', 'surname'), ('Отчество', 'patronymic')]:
            box, inp = create_input(hint, h=dp(40))
            self.reg_fields[key] = inp
            right.add_widget(box)
        birth_layout = BoxLayout(size_hint_y=None, height=dp(40), spacing=dp(5))
        birth_box, self.birth_date_inp = create_input('Дата рождения *', h=dp(40))
        birth_btn = create_btn('Дата', w=dp(80), h=dp(40))
        birth_btn.bind(on_press=lambda x: self.show_date_picker('birth'))
        birth_layout.add_widget(birth_box)
        birth_layout.add_widget(birth_btn)
        right.add_widget(birth_layout)
        role_layout = BoxLayout(size_hint_y=None, height=dp(40), spacing=dp(5))
        role_label = Label(text='Кем входите *', size_hint_x=0.4, color=THEME['text_sec'], halign='right')
        self.role_spinner = Spinner(text='Студент', values=['Студент', 'Арендодатель', 'Юрист'],
            size_hint_x=0.6, background_color=(1,1,1,1), background_normal='', color=THEME['text'], bold=True)
        role_layout.add_widget(role_label)
        role_layout.add_widget(self.role_spinner)
        right.add_widget(role_layout)
        reg_btn = create_btn('Далее', w=dp(200), h=dp(50), fs=dp(16))
        reg_btn.bind(on_press=self.do_register)
        right.add_widget(reg_btn)
        right_scroll.add_widget(right)
        main.add_widget(right_scroll)
        self.add_widget(main)
        self.birth_date_text = ''
    
    def show_date_picker(self, field):
        def on_date_selected(d):
            date_str = d.strftime('%Y-%m-%d')
            setattr(self, f'{field}_date_text', date_str)
            if field == 'birth':
                self.birth_date_inp.text = date_str
        CalendarPopup(callback=on_date_selected).open()
    
    def do_login(self, inst):
        try:
            role = self.selected_role
            model_map = {'student': Student, 'landlord': Landlord, 'lawyer': Lawyer}
            user = session.execute(
                select(model_map[role]).where(model_map[role].email == self.email.text)
            ).scalar_one_or_none()
            if user and check_password_hash(user.password_hash, self.password.text):
                home = self.manager.get_screen('home')
                home.user = user
                home.role = role
                home.selected_role = role
                setattr(self.manager, 'current', 'home')
            else:
                show_msg('Ошибка', 'Неверный email или пароль', THEME['danger'])
        except Exception as e:
            session.rollback()
            show_msg('Ошибка БД', str(e), THEME['danger'])
    
    def do_register(self, inst):
        email = self.reg_fields['email'].text.strip()
        password = self.reg_fields['password'].text
        password_confirm = self.reg_fields['password_confirm'].text
        name = self.reg_fields['name'].text.strip()
        surname = self.reg_fields['surname'].text.strip()
        patronymic = self.reg_fields['patronymic'].text.strip()
        role_text = self.role_spinner.text
        birth_date_text = self.birth_date_text
        
        if not email or not password or not password_confirm or not name or not surname or not birth_date_text:
            show_msg('Ошибка', 'Заполните все обязательные поля', THEME['danger'])
            return
        if password != password_confirm:
            show_msg('Ошибка', 'Пароли не совпадают', THEME['danger'])
            return
        if len(password) < 6:
            show_msg('Ошибка', 'Пароль должен быть не менее 6 символов', THEME['danger'])
            return
        
        try:
            role_map = {'Студент': 'student', 'Арендодатель': 'landlord', 'Юрист': 'lawyer'}
            role = role_map[role_text]
            model_map = {'student': Student, 'landlord': Landlord, 'lawyer': Lawyer}
            existing = session.execute(
                select(model_map[role]).where(model_map[role].email == email)
            ).scalar_one_or_none()
            if existing:
                show_msg('Ошибка', 'Пользователь с таким email уже существует', THEME['danger'])
                return
            
            password_hash = generate_password_hash(password)
            birth_date = datetime.strptime(birth_date_text, '%Y-%m-%d').date() if birth_date_text else None
            full_name = f'{surname} {name} {patronymic}'.strip()
            
            if role == 'student':
                new_user = Student(email=email, password_hash=password_hash, full_name=full_name, 
                    patronymic=patronymic, phone_number='', activity_status='active', 
                    registration_date=date.today(), birth_date=birth_date)
            elif role == 'landlord':
                new_user = Landlord(email=email, password_hash=password_hash, full_name=full_name, 
                    patronymic=patronymic, phone_number='', activity_status='active', 
                    registration_date=date.today(), birth_date=birth_date)
            else:
                new_user = Lawyer(email=email, password_hash=password_hash, full_name=full_name, 
                    patronymic=patronymic, phone_number='', activity_status=1, license_number='12345', 
                    registration_date=date.today(), birth_date=birth_date)
            
            session.add(new_user)
            session.commit()
            show_msg('Успех', 'Вы зарегистрированы!', THEME['success'])
            for inp in self.reg_fields.values():
                inp.text = ''
            self.birth_date_text = ''
        except Exception as e:
            session.rollback()
            show_msg('Ошибка', str(e), THEME['danger'])

class HomeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'home'
        self.user = None
        self.role = 'student'
        self.selected_role = 'student'
        layout = BoxLayout(orientation='vertical')
        
        top = BoxLayout(size_hint_y=None, height=dp(60), padding=[dp(20), dp(10)], spacing=dp(10))
        top.add_widget(Label(text='Хатка', font_size=dp(24), bold=True, color=THEME['primary'], size_hint_x=0.2))
        search_box, self.search = create_input('Поиск жилья...')
        self.search.bind(text=self.load_data)
        top.add_widget(search_box)
        filter_btn = create_btn('Фильтр', bg=THEME['surface'], tc=THEME['primary'], w=dp(100), h=dp(40))
        filter_btn.bind(on_press=self.show_filters)
        top.add_widget(filter_btn)
        profile_btn = create_btn('Профиль', w=dp(100), h=dp(40))
        profile_btn.bind(on_press=lambda x: (self.manager.get_screen('profile').load_profile(), 
                                            setattr(self.manager, 'current', 'profile')))
        top.add_widget(profile_btn)
        logout_btn = create_btn('Выйти', bg=THEME['danger'], w=dp(80), h=dp(40))
        logout_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'role_select'))
        top.add_widget(logout_btn)
        layout.add_widget(top)
        
        scroll = ScrollView(size_hint=(1, 1), do_scroll_x=False)
        content = BoxLayout(orientation='vertical', padding=[dp(20), 0, dp(20), dp(20)], 
                           spacing=dp(10), size_hint_y=None)
        content.bind(minimum_height=content.setter('height'))
        self.grid = GridLayout(cols=1, spacing=dp(10), size_hint_y=None)
        self.grid.bind(minimum_height=self.grid.setter('height'))
        content.add_widget(self.grid)
        scroll.add_widget(content)
        layout.add_widget(scroll)
        self.add_widget(layout)
        self.filter_min_price = 0
        self.filter_max_price = 100000
        self.filter_min_rating = 0
    
    def on_enter(self):
        if self.user:
            self.load_data()
    
    def show_filters(self, inst):
        popup = Popup(title='Фильтры', size_hint=(0.5, 0.7))
        content = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(10))
        content.add_widget(Label(text=f'Мин. цена: {self.filter_min_price}', 
                                size_hint_y=None, height=dp(30)))
        min_price_slider = Slider(min=0, max=50000, value=self.filter_min_price, 
                                 size_hint_y=None, height=dp(40))
        min_price_slider.bind(value=lambda x, v: setattr(self, 'filter_min_price', int(v)))
        content.add_widget(min_price_slider)
        content.add_widget(Label(text=f'Макс. цена: {self.filter_max_price}', 
                                size_hint_y=None, height=dp(30)))
        max_price_slider = Slider(min=0, max=100000, value=self.filter_max_price, 
                                 size_hint_y=None, height=dp(40))
        max_price_slider.bind(value=lambda x, v: setattr(self, 'filter_max_price', int(v)))
        content.add_widget(max_price_slider)
        content.add_widget(Label(text=f'Мин. рейтинг: {self.filter_min_rating}', 
                                size_hint_y=None, height=dp(30)))
        rating_slider = Slider(min=0, max=5, value=self.filter_min_rating, 
                              size_hint_y=None, height=dp(40))
        rating_slider.bind(value=lambda x, v: setattr(self, 'filter_min_rating', round(v, 1)))
        content.add_widget(rating_slider)
        apply_btn = create_btn('Применить', w=dp(150))
        apply_btn.bind(on_press=lambda x: (self.load_data(), popup.dismiss()))
        content.add_widget(apply_btn)
        popup.content = content
        popup.open()
    
    def load_data(self, *args):
        self.grid.clear_widgets()
        try:
            stmt = select(Housing).where(Housing.status == 'available')
            q = self.search.text.strip().lower()
            if q:
                stmt = stmt.where(Housing.address.ilike(f'%{q}%'))
            stmt = stmt.where(Housing.price_per_month >= self.filter_min_price)
            stmt = stmt.where(Housing.price_per_month <= self.filter_max_price)
            if self.filter_min_rating > 0:
                stmt = stmt.where(Housing.rating >= self.filter_min_rating)
            
            items = session.execute(stmt).scalars().all()
            
            if not items:
                self.grid.add_widget(Label(
                    text='Жилье не найдено',
                    color=THEME['text_sec'],
                    halign='center',
                    size_hint_y=None,
                    height=dp(100)
                ))
                return
            
            for h in items:
                card = create_white_card()
                card.orientation = 'horizontal'
                card.size_hint = (None, None)
                card.width = Window.width - dp(40)
                card.height = dp(120)
                
                if h.photo:
                    img_widget = create_image_widget(h.photo, width=dp(100))
                    if img_widget:
                        card.add_widget(img_widget)
                
                info = BoxLayout(orientation='vertical', size_hint_x=1, padding=[dp(10), 0], spacing=dp(4))
                info.add_widget(Label(text='Сдается квартира', font_size=dp(16), 
                                    bold=True, color=THEME['text'], halign='left', 
                                    size_hint_y=None, height=dp(24), text_size=(dp(400), None)))
                info.add_widget(Label(text=f'Рейтинг: {create_stars(h.rating or 0)}', 
                                    font_size=dp(12), color=THEME['warning'], halign='left', 
                                    size_hint_y=None, height=dp(20)))
                info.add_widget(Label(text=h.address, font_size=dp(12), color=THEME['text_sec'], 
                                    halign='left', size_hint_y=None, height=dp(20), text_size=(dp(400), None)))
                info.add_widget(Label(text=f'До вуза: {h.distance_to_university or 0} мин', 
                                    font_size=dp(12), color=THEME['text_sec'], halign='left', 
                                    size_hint_y=None, height=dp(20)))
                
                bottom_row = BoxLayout(size_hint_y=None, height=dp(40))
                bottom_row.add_widget(Label(text=f'Цена: {int(h.price_per_month)} р./мес', 
                                        font_size=dp(14), bold=True, color=THEME['primary'], 
                                        halign='right', size_hint_x=0.3))
                btn = create_btn('Подробнее', w=dp(100), h=dp(36))
                btn.bind(on_press=lambda x, hid=h.id: self.open_detail(hid))
                bottom_row.add_widget(btn)
                info.add_widget(bottom_row)
                card.add_widget(info)
                self.grid.add_widget(card)
        except Exception as e:
            session.rollback()
            self.grid.add_widget(Label(
                text=f'Ошибка загрузки данных',
                color=THEME['danger'],
                halign='center',
                size_hint_y=None,
                height=dp(100)
            ))
    
    def open_detail(self, hid):
        screen = self.manager.get_screen('detail')
        screen.housing_id = hid
        screen.load_data()
        setattr(self.manager, 'current', 'detail')

class DetailScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'detail'
        self.housing_id = None
        layout = BoxLayout(orientation='vertical')
        layout.add_widget(create_top_nav('Объявление'))
        scroll = ScrollView(size_hint=(1, 1), do_scroll_x=False)
        self.content = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(15), size_hint_y=None)
        self.content.bind(minimum_height=self.content.setter('height'))
        scroll.add_widget(self.content)
        layout.add_widget(scroll)
        self.add_widget(layout)
    
    def load_data(self):
        self.content.clear_widgets()
        try:
            h = session.execute(select(Housing).where(Housing.id == self.housing_id)).scalar_one_or_none()
            if not h:
                return
            
            top_row = BoxLayout(orientation='horizontal', spacing=dp(20), size_hint_y=None, height=dp(300))
            if h.photo:
                img = create_image_widget(h.photo, height=dp(300))
                if img:
                    top_row.add_widget(img)
            
            info = BoxLayout(orientation='vertical', size_hint_x=0.5, spacing=dp(8))
            info.add_widget(Label(text='СДАЕТСЯ КВАРТИРА', 
                                 font_size=dp(24), bold=True, color=THEME['text'], 
                                 halign='left', size_hint_y=None, height=dp(40)))
            info.add_widget(Label(text=f'Рейтинг: {create_stars(h.rating or 0)}', 
                                 font_size=dp(14), color=THEME['warning'], 
                                 size_hint_y=None, height=dp(24)))
            info.add_widget(Label(text=f'{int(h.price_per_month)} руб/мес', 
                                 font_size=dp(20), bold=True, color=THEME['primary'], 
                                 size_hint_y=None, height=dp(30)))
            for ch in [f'Площадь: {h.housing_area or 0} м2', 
                      f'Этаж: {h.floor or 1}/{h.total_floors or 9}', 
                      f'Удобства: {h.conveniences or "не указаны"}']:
                info.add_widget(Label(text=ch, font_size=dp(13), color=THEME['text'], 
                                     halign='left', size_hint_y=None, height=dp(24)))
            top_row.add_widget(info)
            self.content.add_widget(top_row)
            
            landlord = session.execute(select(Landlord).where(Landlord.id == h.landlord_id)).scalar_one_or_none()
            if landlord:
                landlord_card = create_white_card()
                landlord_card.orientation = 'horizontal'
                landlord_card.size_hint_y = None
                landlord_card.height = dp(100)
                landlord_info = BoxLayout(orientation='vertical', padding=[dp(10), 0])
                landlord_info.add_widget(Label(text=landlord.full_name or '', 
                                              font_size=dp(16), bold=True, color=THEME['text'], 
                                              size_hint_y=None, height=dp(24)))
                landlord_info.add_widget(Label(text=f'Рейтинг: {create_stars(landlord.rating or 0)}', 
                                              font_size=dp(13), color=THEME['warning'], 
                                              size_hint_y=None, height=dp(24)))
                landlord_card.add_widget(landlord_info)
                self.content.add_widget(landlord_card)
            
            if self.manager.get_screen('home').role == 'student':
                apply_btn = create_btn('Создать заявку', w=dp(200), h=dp(44), fs=dp(16))
                apply_btn.bind(on_press=lambda x: self.open_application(h.id))
                self.content.add_widget(apply_btn)
            
            desc_card = create_white_card()
            desc_card.size_hint_y = None
            desc_card.height = dp(150)
            desc_label = Label(text=h.description or 'Описание отсутствует', 
                              font_size=dp(14), color=THEME['text'], halign='left', valign='top')
            desc_label.bind(size=desc_label.setter('text_size'))
            desc_card.add_widget(desc_label)
            self.content.add_widget(desc_card)
        except Exception as e:
            session.rollback()
            self.content.add_widget(Label(text=f'Ошибка: {e}', color=THEME['danger']))
    
    def open_application(self, housing_id):
        screen = self.manager.get_screen('application')
        screen.housing_id = housing_id
        screen.current_step = 1
        screen.load_step()
        setattr(self.manager, 'current', 'application')

class ApplicationScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'application'
        self.housing_id = None
        self.current_step = 1
        self.rental_months = 3
        self.arrival_date = ''
        layout = BoxLayout(orientation='vertical')
        layout.add_widget(create_top_nav('Создание заявки'))
        scroll = ScrollView(size_hint=(1, 1), do_scroll_x=False)
        self.content = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(15), size_hint_y=None)
        self.content.bind(minimum_height=self.content.setter('height'))
        scroll.add_widget(self.content)
        layout.add_widget(scroll)
        self.add_widget(layout)
    
    def load_step(self):
        self.content.clear_widgets()
        steps_indicator = BoxLayout(size_hint_y=None, height=dp(40), spacing=dp(10))
        for i in range(1, 4):
            step_box = BoxLayout(size_hint_x=0.33)
            with step_box.canvas.before:
                Color(*hex_to_rgba(THEME['primary'] if i <= self.current_step else THEME['border']))
                step_box.rect = RoundedRectangle(pos=step_box.pos, size=step_box.size, radius=[8])
            step_box.bind(pos=lambda i, v: setattr(step_box.rect, 'pos', v), 
                         size=lambda i, v: setattr(step_box.rect, 'size', v))
            step_box.add_widget(Label(text=f'Шаг {i}', 
                                     color=(1,1,1,1) if i <= self.current_step else THEME['text_sec'], 
                                     bold=True))
            steps_indicator.add_widget(step_box)
        self.content.add_widget(steps_indicator)
        if self.current_step == 1:
            self.render_step1()
        elif self.current_step == 2:
            self.render_step2()
        elif self.current_step == 3:
            self.render_step3()
    
    def render_step1(self):
        card = create_white_card()
        card.size_hint_y = None
        card.height = dp(400)
        card.add_widget(Label(text='Шаг 1: Срок аренды', font_size=dp(18), bold=True, 
                             color=THEME['primary'], size_hint_y=None, height=dp(30)))
        card.add_widget(Label(text='Выберите срок аренды:', size_hint_y=None, height=dp(24)))
        months_box = BoxLayout(size_hint_y=None, height=dp(40), spacing=dp(10))
        for m in [3, 6, 9, 10]:
            btn = ToggleButton(text=f'{m} мес', group='months', 
                              state='down' if m == self.rental_months else 'normal', 
                              background_color=hex_to_rgba(THEME['primary']), 
                              background_normal='', color=(1,1,1,1))
            btn.bind(state=lambda x, s, val=m: setattr(self, 'rental_months', val) if s == 'down' else None)
            months_box.add_widget(btn)
        card.add_widget(months_box)
        card.add_widget(Label(text='Дата заезда:', size_hint_y=None, height=dp(24)))
        date_layout = BoxLayout(size_hint_y=None, height=dp(40), spacing=dp(5))
        self.arrival_inp = TextInput(text=self.arrival_date, hint_text='ГГГГ-ММ-ДД', 
                                    multiline=False, size_hint_x=0.7)
        date_layout.add_widget(self.arrival_inp)
        cal_btn = create_btn('Дата', w=dp(80), h=dp(40))
        cal_btn.bind(on_press=lambda x: self.pick_date('arrival'))
        date_layout.add_widget(cal_btn)
        card.add_widget(date_layout)
        card.add_widget(Label(text='Дата выезда (автоматически):', size_hint_y=None, height=dp(24)))
        self.departure_label = Label(text='Выберите дату заезда', size_hint_y=None, 
                                    height=dp(30), color=THEME['text_sec'])
        card.add_widget(self.departure_label)
        next_btn = create_btn('Далее', w=dp(200), h=dp(50), fs=dp(16))
        next_btn.bind(on_press=lambda x: self.next_step())
        card.add_widget(next_btn)
        self.content.add_widget(card)
    
    def pick_date(self, field):
        def on_date_selected(d):
            date_str = d.strftime('%Y-%m-%d')
            if field == 'arrival':
                self.arrival_inp.text = date_str
                self.calculate_departure()
        CalendarPopup(callback=on_date_selected).open()
    
    def calculate_departure(self):
        try:
            arrival = datetime.strptime(self.arrival_inp.text, '%Y-%m-%d').date()
            departure = arrival + timedelta(days=self.rental_months * 30)
            self.departure_label.text = f'{departure}'
            self.arrival_date = self.arrival_inp.text
        except:
            self.departure_label.text = 'Неверный формат даты'
    
    def render_step2(self):
        card = create_white_card()
        card.size_hint_y = None
        card.height = dp(450)
        card.add_widget(Label(text='Шаг 2: Данные о себе', font_size=dp(18), bold=True, 
                             color=THEME['primary'], size_hint_y=None, height=dp(30)))
        try:
            user = self.manager.get_screen('home').user
            name_parts = user.full_name.split() if user and user.full_name else ['', '', '']
        except:
            name_parts = ['', '', '']
            user = None
        
        self.step2_fields = {}
        for hint, key, default in [('Имя *', 'name', name_parts[1] if len(name_parts) > 1 else ''), 
                                    ('Фамилия *', 'surname', name_parts[0] if name_parts else ''),
                                    ('Отчество *', 'patronymic', name_parts[2] if len(name_parts) > 2 else ''), 
                                    ('Дата рождения *', 'birth_date', str(user.birth_date) if user and user.birth_date else '')]:
            box, inp = create_input(hint)
            inp.text = default
            self.step2_fields[key] = inp
            card.add_widget(box)
        card.add_widget(Label(text='ВУЗ *', size_hint_y=None, height=dp(24)))
        self.university_spinner = Spinner(text='СТЭК', 
                                         values=['СТЭК', 'СГУ', 'СГУ им. Питирима Сорокина', 'Коми филиал ПГУПС'], 
                                         size_hint_y=None, height=dp(40), 
                                         background_color=(1,1,1,1), background_normal='')
        card.add_widget(self.university_spinner)
        card.add_widget(Label(text='Курс *', size_hint_y=None, height=dp(24)))
        self.course_spinner = Spinner(text='1', values=['1', '2', '3', '4', '5'], 
                                     size_hint_y=None, height=dp(40), 
                                     background_color=(1,1,1,1), background_normal='')
        card.add_widget(self.course_spinner)
        btns = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(10))
        back_btn = create_btn('Назад', bg=THEME['surface'], tc=THEME['primary'], w=dp(150))
        back_btn.bind(on_press=lambda x: self.prev_step())
        next_btn = create_btn('Далее', w=dp(150))
        next_btn.bind(on_press=lambda x: self.next_step())
        btns.add_widget(back_btn)
        btns.add_widget(next_btn)
        card.add_widget(btns)
        self.content.add_widget(card)
    
    def render_step3(self):
        card = create_white_card()
        card.size_hint_y = None
        card.height = dp(400)
        card.add_widget(Label(text='Шаг 3: Подтверждение', font_size=dp(18), bold=True, 
                             color=THEME['primary'], size_hint_y=None, height=dp(30)))
        doc_box = BoxLayout(size_hint_y=None, height=dp(200), padding=dp(10))
        with doc_box.canvas.before:
            Color(0.95, 0.95, 0.95, 1)
            doc_box.rect = RoundedRectangle(pos=doc_box.pos, size=doc_box.size, radius=[8])
        doc_box.bind(pos=lambda i, v: setattr(doc_box.rect, 'pos', v), 
                    size=lambda i, v: setattr(doc_box.rect, 'size', v))
        h = session.execute(select(Housing).where(Housing.id == self.housing_id)).scalar_one_or_none()
        doc_text = f"ДОГОВОР АРЕНДЫ ЖИЛЬЯ\n\nАдрес: {h.address if h else ''}\nСрок: {self.rental_months} мес\nЗаезд: {self.arrival_inp.text if hasattr(self, 'arrival_inp') else ''}\nВыезд: {self.departure_label.text if hasattr(self, 'departure_label') else ''}\nАрендатор: {self.step2_fields.get('surname', TextInput()).text} {self.step2_fields.get('name', TextInput()).text}"
        doc_label = Label(text=doc_text, font_size=dp(12), color=THEME['text'], 
                         halign='left', valign='top')
        doc_label.bind(size=doc_label.setter('text_size'))
        doc_box.add_widget(doc_label)
        card.add_widget(doc_box)
        agree_layout = BoxLayout(size_hint_y=None, height=dp(40), spacing=dp(10))
        self.agree_checkbox = CheckBox(active=False, size_hint=(None, None), size=(dp(30), dp(30)))
        agree_layout.add_widget(self.agree_checkbox)
        agree_layout.add_widget(Label(text='Согласен/на на обработку персональных данных *', 
                                     font_size=dp(13), color=THEME['text']))
        card.add_widget(agree_layout)
        btns = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(10))
        back_btn = create_btn('Назад', bg=THEME['surface'], tc=THEME['primary'], w=dp(150))
        back_btn.bind(on_press=lambda x: self.prev_step())
        send_btn = create_btn('Отправить', w=dp(150), bg=THEME['success'])
        send_btn.bind(on_press=lambda x: self.send_application())
        btns.add_widget(back_btn)
        btns.add_widget(send_btn)
        card.add_widget(btns)
        self.content.add_widget(card)
    
    def next_step(self):
        if self.current_step < 3:
            self.current_step += 1
            self.load_step()
    
    def prev_step(self):
        try:
            if self.current_step > 1:
                self.current_step -= 1
                self.load_step()
        except Exception as e:
            session.rollback()
            self.current_step = 1
            self.load_step()
    
    def send_application(self):
        if not self.agree_checkbox.active:
            show_msg('Ошибка', 'Необходимо согласиться на обработку персональных данных', THEME['danger'])
            return
        try:
            user = self.manager.get_screen('home').user
            arrival = datetime.strptime(self.arrival_inp.text, '%Y-%m-%d').date()
            departure = arrival + timedelta(days=self.rental_months * 30)
            app = RentalApplication(id_housing=self.housing_id, id_student=user.id, 
                                   desired_arrival_date=arrival, desired_departure_date=departure, 
                                   rental_months=self.rental_months,
                                   student_name=self.step2_fields['name'].text, 
                                   student_surname=self.step2_fields['surname'].text, 
                                   student_patronymic=self.step2_fields['patronymic'].text,
                                   student_birth_date=datetime.strptime(self.step2_fields['birth_date'].text, 
                                                                       '%Y-%m-%d').date() if self.step2_fields['birth_date'].text else None,
                                   student_university=self.university_spinner.text, 
                                   student_course=self.course_spinner.text, 
                                   agreed_to_processing=1, date_of_submission=date.today(), 
                                   status='pending')
            session.add(app)
            session.commit()
            show_msg('Успех', 'Ваша заявка отправлена на рассмотрение!', THEME['success'])
            self.manager.get_screen('home').load_data()
            setattr(self.manager, 'current', 'home')
        except Exception as e:
            session.rollback()
            show_msg('Ошибка', str(e), THEME['danger'])

class ProfileScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'profile'
        layout = BoxLayout(orientation='vertical')
        layout.add_widget(create_top_nav('Мой профиль'))
        scroll = ScrollView(size_hint=(1, 1), do_scroll_x=False)
        self.content = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(15), size_hint_y=None)
        self.content.bind(minimum_height=self.content.setter('height'))
        scroll.add_widget(self.content)
        layout.add_widget(scroll)
        self.add_widget(layout)
    
    def load_profile(self):
        self.content.clear_widgets()
        try:
            home = self.manager.get_screen('home')
            user = home.user
            role = home.role
            if not user:
                return
            
            header = create_white_card()
            header.size_hint_y = None
            header.height = dp(200)
            header.orientation = 'vertical'
            header.spacing = dp(10)
            header.padding = dp(20)
            
            header.add_widget(Label(text=user.full_name or '', font_size=dp(22), bold=True, 
                                 color=THEME['text'], halign='center', size_hint_y=None, height=dp(35)))
            
            city = getattr(user, 'city', 'Сыктывкар') or 'Сыктывкар'
            age = ''
            if user.birth_date:
                age = date.today().year - user.birth_date.year
            
            info_text = f'Город: {city}'
            if age:
                info_text += f' | Возраст: {age}'
            
            header.add_widget(Label(text=info_text, font_size=dp(14), color=THEME['text_sec'], 
                                   halign='center', size_hint_y=None, height=dp(24)))
            
            if role == 'student':
                header.add_widget(Label(text=f'ВУЗ: {user.university or "не указан"} | Курс: {user.university_course or "не указан"}', 
                                     font_size=dp(14), color=THEME['text_sec'], halign='center', 
                                     size_hint_y=None, height=dp(24)))
            elif role == 'landlord':
                years = getattr(user, 'years_on_site', 1) or 1
                header.add_widget(Label(text=f'На сайте: {years} лет', 
                                     font_size=dp(14), color=THEME['text_sec'], halign='center', 
                                     size_hint_y=None, height=dp(24)))
            elif role == 'lawyer':
                exp = getattr(user, 'experience_years', 1) or 1
                rating = getattr(user, 'lawyer_rating', 0.0) or 0.0
                header.add_widget(Label(text=f'Стаж: {exp} лет | Рейтинг: {create_stars(rating)}', 
                                     font_size=dp(14), color=THEME['text_sec'], halign='center', 
                                     size_hint_y=None, height=dp(24)))
            
            edit_btn = create_btn('Редактировать профиль', w=dp(180), h=dp(36))
            edit_btn.bind(on_press=lambda x: self.edit_profile())
            header.add_widget(edit_btn)
            
            self.content.add_widget(header)
            
            sections = []
            if role == 'student':
                sections = [('Мои заявки', 'student_applications'), ('Избранное', 'favorites'), 
                           ('Платежи', 'payments'), ('Консультации', 'consultations')]
            elif role == 'landlord':
                sections = [('Мои объекты', 'my_objects'), ('Заявки', 'landlord_applications'), 
                           ('Договоры', 'landlord_contracts'), ('Финансы', 'finances')]
            elif role == 'lawyer':
                sections = [('Шаблоны', 'templates'), ('Консультации', 'lawyer_consultations'), 
                           ('Отзывы', 'lawyer_reviews')]
            
            grid = GridLayout(cols=2, spacing=dp(15), size_hint_y=None, height=dp(300))
            for title, section_id in sections:
                card = create_white_card()
                card.size_hint = (None, None)
                card.width = dp(250)
                card.height = dp(140)
                card.add_widget(Label(text=title, font_size=dp(16), bold=True, color=THEME['text'], 
                                     halign='center'))
                btn = create_btn('Открыть', w=dp(120), h=dp(36))
                btn.bind(on_press=lambda x, s=section_id: self.open_section(s))
                card.add_widget(btn)
                grid.add_widget(card)
            self.content.add_widget(grid)
        except Exception as e:
            session.rollback()
            self.content.add_widget(Label(text=f'Ошибка: {e}', color=THEME['danger']))
    
    def edit_profile(self):
        home = self.manager.get_screen('home')
        user = home.user
        role = home.role
        popup = Popup(title='Редактировать профиль', size_hint=(0.6, 0.7))
        content = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(10))
        fields = {}
        for hint, key, default in [('Фамилия', 'surname', user.full_name.split()[0] if user.full_name else ''),
                                    ('Имя', 'name', user.full_name.split()[1] if len(user.full_name.split()) > 1 else ''),
                                    ('Город', 'city', getattr(user, 'city', 'Сыктывкар') or 'Сыктывкар'),
                                    ('Телефон', 'phone', user.phone_number or '')]:
            box, inp = create_input(hint)
            inp.text = default
            fields[key] = inp
            content.add_widget(box)
        save_btn = create_btn('Сохранить', w=dp(150))
        def save(x):
            try:
                user.full_name = f"{fields['surname'].text} {fields['name'].text}".strip()
                if hasattr(user, 'city'):
                    user.city = fields['city'].text
                user.phone_number = fields['phone'].text
                session.commit()
                show_msg('Успех', 'Профиль обновлен!', THEME['success'])
                popup.dismiss()
                self.load_profile()
            except Exception as e:
                session.rollback()
                show_msg('Ошибка', str(e), THEME['danger'])
        save_btn.bind(on_press=save)
        content.add_widget(save_btn)
        popup.content = content
        popup.open()
    
    def open_section(self, section_id):
        section_screens = {'student_applications': 'student_applications', 'favorites': 'favorites', 
                          'payments': 'payments', 'consultations': 'consultations',
                          'my_objects': 'my_objects', 'landlord_applications': 'landlord_applications', 
                          'landlord_contracts': 'landlord_contracts', 'finances': 'finances',
                          'templates': 'templates', 'lawyer_consultations': 'lawyer_consultations', 
                          'lawyer_reviews': 'lawyer_reviews'}
        screen_name = section_screens.get(section_id)
        if screen_name and self.manager.has_screen(screen_name):
            screen = self.manager.get_screen(screen_name)
            if hasattr(screen, 'load_data'):
                screen.load_data()
            setattr(self.manager, 'current', screen_name)

class StudentApplicationsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'student_applications'
        layout = BoxLayout(orientation='vertical')
        layout.add_widget(create_top_nav('Мои заявки'))
        scroll = ScrollView(size_hint=(1, 1), do_scroll_x=False)
        self.content = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(10), size_hint_y=None)
        self.content.bind(minimum_height=self.content.setter('height'))
        scroll.add_widget(self.content)
        layout.add_widget(scroll)
        self.add_widget(layout)
    
    def load_data(self):
        self.content.clear_widgets()
        try:
            user = self.manager.get_screen('home').user
            apps = session.execute(select(RentalApplication).where(RentalApplication.id_student == user.id)).scalars().all()
            if not apps:
                self.content.add_widget(Label(text='У вас пока нет заявок', color=THEME['text_sec'], 
                                             halign='center', size_hint_y=None, height=dp(100)))
                return
            for app in apps:
                card = create_white_card()
                card.size_hint_y = None
                card.height = dp(120)
                card.add_widget(Label(text=f'Заявка #{app.id}', font_size=dp(14), bold=True, 
                                     color=THEME['text'], size_hint_y=None, height=dp(24)))
                card.add_widget(Label(text=f'Период: {app.desired_arrival_date} - {app.desired_departure_date}', 
                                     font_size=dp(12), color=THEME['text_sec'], 
                                     size_hint_y=None, height=dp(24)))
                card.add_widget(Label(text=f'Статус: {app.status}', font_size=dp(12), 
                                     color=THEME['primary'], size_hint_y=None, height=dp(24)))
                self.content.add_widget(card)
        except Exception as e:
            session.rollback()
            self.content.add_widget(Label(text=f'Ошибка: {e}', color=THEME['danger']))

class FavoritesScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'favorites'
        layout = BoxLayout(orientation='vertical')
        layout.add_widget(create_top_nav('Избранное'))
        scroll = ScrollView(size_hint=(1, 1), do_scroll_x=False)
        self.content = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(10), size_hint_y=None)
        self.content.bind(minimum_height=self.content.setter('height'))
        scroll.add_widget(self.content)
        layout.add_widget(scroll)
        self.add_widget(layout)
    
    def load_data(self):
        self.content.clear_widgets()
        try:
            user = self.manager.get_screen('home').user
            favorites = session.execute(select(Favorite).where(Favorite.id_student == user.id)).scalars().all()
            if not favorites:
                self.content.add_widget(Label(text='В избранном пока пусто', color=THEME['text_sec'], 
                                             halign='center', size_hint_y=None, height=dp(100)))
                return
            for fav in favorites:
                h = session.execute(select(Housing).where(Housing.id == fav.id_housing)).scalar_one_or_none()
                if not h:
                    continue
                card = create_white_card()
                card.orientation = 'horizontal'
                card.size_hint_y = None
                card.height = dp(100)
                if h.photo:
                    img = create_image_widget(h.photo, width=dp(80))
                    if img:
                        card.add_widget(img)
                info = BoxLayout(orientation='vertical', padding=[dp(10), 0])
                info.add_widget(Label(text='Сдается квартира', font_size=dp(14), 
                                     bold=True, color=THEME['text'], size_hint_y=None, height=dp(24)))
                info.add_widget(Label(text=h.address, font_size=dp(12), color=THEME['text_sec'], 
                                     size_hint_y=None, height=dp(24)))
                info.add_widget(Label(text=f'{int(h.price_per_month)} руб/мес', 
                                     font_size=dp(13), color=THEME['primary'], 
                                     size_hint_y=None, height=dp(24)))
                card.add_widget(info)
                self.content.add_widget(card)
        except Exception as e:
            session.rollback()
            self.content.add_widget(Label(text=f'Ошибка: {e}', color=THEME['danger']))

class PaymentsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'payments'
        layout = BoxLayout(orientation='vertical')
        layout.add_widget(create_top_nav('Платежи'))
        scroll = ScrollView(size_hint=(1, 1), do_scroll_x=False)
        self.content = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(10), size_hint_y=None)
        self.content.bind(minimum_height=self.content.setter('height'))
        scroll.add_widget(self.content)
        layout.add_widget(scroll)
        self.add_widget(layout)
    
    def load_data(self):
        self.content.clear_widgets()
        try:
            user = self.manager.get_screen('home').user
            payments = session.execute(select(Payment).where(Payment.id_student == user.id)).scalars().all()
            if not payments:
                self.content.add_widget(Label(text='Платежей пока нет', color=THEME['text_sec'], 
                                             halign='center', size_hint_y=None, height=dp(100)))
                return
            for p in payments:
                card = create_white_card()
                card.size_hint_y = None
                card.height = dp(80)
                card.add_widget(Label(text=f'{p.payment_date} | {int(p.amount)} руб', 
                                     font_size=dp(14), bold=True, color=THEME['text'], 
                                     size_hint_y=None, height=dp(24)))
                card.add_widget(Label(text=p.description or 'Платеж', font_size=dp(12), 
                                     color=THEME['text_sec'], size_hint_y=None, height=dp(24)))
                self.content.add_widget(card)
        except Exception as e:
            session.rollback()
            self.content.add_widget(Label(text=f'Ошибка: {e}', color=THEME['danger']))

class ConsultationsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'consultations'
        layout = BoxLayout(orientation='vertical')
        layout.add_widget(create_top_nav('Консультации'))
        scroll = ScrollView(size_hint=(1, 1), do_scroll_x=False)
        self.content = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(10), size_hint_y=None)
        self.content.bind(minimum_height=self.content.setter('height'))
        scroll.add_widget(self.content)
        layout.add_widget(scroll)
        self.add_widget(layout)
    
    def load_data(self):
        self.content.clear_widgets()
        self.content.add_widget(Label(text='Консультаций пока нет', color=THEME['text_sec'], 
                                     halign='center', size_hint_y=None, height=dp(100)))

class MyObjectsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'my_objects'
        layout = BoxLayout(orientation='vertical')
        layout.add_widget(create_top_nav('Мои объекты'))
        scroll = ScrollView(size_hint=(1, 1), do_scroll_x=False)
        self.content = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(10), size_hint_y=None)
        self.content.bind(minimum_height=self.content.setter('height'))
        scroll.add_widget(self.content)
        layout.add_widget(scroll)
        self.add_widget(layout)
    
    def load_data(self):
        self.content.clear_widgets()
        try:
            user = self.manager.get_screen('home').user
            housings = session.execute(select(Housing).where(Housing.landlord_id == user.id)).scalars().all()
            if not housings:
                self.content.add_widget(Label(text='У вас пока нет объектов', color=THEME['text_sec'], 
                                             halign='center', size_hint_y=None, height=dp(100)))
                return
            for h in housings:
                card = create_white_card()
                card.orientation = 'horizontal'
                card.size_hint_y = None
                card.height = dp(100)
                if h.photo:
                    img = create_image_widget(h.photo, width=dp(80))
                    if img:
                        card.add_widget(img)
                info = BoxLayout(orientation='vertical', padding=[dp(10), 0])
                info.add_widget(Label(text='Сдается квартира', font_size=dp(14), 
                                     bold=True, color=THEME['text'], size_hint_y=None, height=dp(24)))
                info.add_widget(Label(text=h.address, font_size=dp(12), color=THEME['text_sec'], 
                                     size_hint_y=None, height=dp(24)))
                info.add_widget(Label(text=f'{int(h.price_per_month)} руб/мес | {h.status}', 
                                     font_size=dp(13), color=THEME['primary'], 
                                     size_hint_y=None, height=dp(24)))
                card.add_widget(info)
                self.content.add_widget(card)
        except Exception as e:
            session.rollback()
            self.content.add_widget(Label(text=f'Ошибка: {e}', color=THEME['danger']))

class LandlordApplicationsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'landlord_applications'
        layout = BoxLayout(orientation='vertical')
        layout.add_widget(create_top_nav('Заявки'))
        scroll = ScrollView(size_hint=(1, 1), do_scroll_x=False)
        self.content = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(10), size_hint_y=None)
        self.content.bind(minimum_height=self.content.setter('height'))
        scroll.add_widget(self.content)
        layout.add_widget(scroll)
        self.add_widget(layout)
    
    def load_data(self):
        self.content.clear_widgets()
        try:
            user = self.manager.get_screen('home').user
            my_housing_ids = [h.id for h in session.execute(select(Housing).where(Housing.landlord_id == user.id)).scalars().all()]
            if not my_housing_ids:
                self.content.add_widget(Label(text='Заявок пока нет', color=THEME['text_sec'], 
                                             halign='center', size_hint_y=None, height=dp(100)))
                return
            apps = session.execute(select(RentalApplication).where(RentalApplication.id_housing.in_(my_housing_ids))).scalars().all()
            if not apps:
                self.content.add_widget(Label(text='Заявок пока нет', color=THEME['text_sec'], 
                                             halign='center', size_hint_y=None, height=dp(100)))
                return
            for app in apps:
                card = create_white_card()
                card.size_hint_y = None
                card.height = dp(120)
                card.add_widget(Label(text=f'Заявка #{app.id} от {app.student_name} {app.student_surname}', 
                                     font_size=dp(14), bold=True, color=THEME['text'], 
                                     size_hint_y=None, height=dp(24)))
                card.add_widget(Label(text=f'Период: {app.desired_arrival_date} - {app.desired_departure_date}', 
                                     font_size=dp(12), color=THEME['text_sec'], 
                                     size_hint_y=None, height=dp(24)))
                card.add_widget(Label(text=f'Статус: {app.status}', font_size=dp(12), 
                                     color=THEME['primary'], size_hint_y=None, height=dp(24)))
                self.content.add_widget(card)
        except Exception as e:
            session.rollback()
            self.content.add_widget(Label(text=f'Ошибка: {e}', color=THEME['danger']))

class LandlordContractsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'landlord_contracts'
        layout = BoxLayout(orientation='vertical')
        layout.add_widget(create_top_nav('Договоры'))
        scroll = ScrollView(size_hint=(1, 1), do_scroll_x=False)
        self.content = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(10), size_hint_y=None)
        self.content.bind(minimum_height=self.content.setter('height'))
        scroll.add_widget(self.content)
        layout.add_widget(scroll)
        self.add_widget(layout)
    
    def load_data(self):
        self.content.clear_widgets()
        try:
            agreements = session.execute(select(LeaseAgreement)).scalars().all()
            if not agreements:
                self.content.add_widget(Label(text='Договоров пока нет', color=THEME['text_sec'], 
                                             halign='center', size_hint_y=None, height=dp(100)))
                return
            for agr in agreements:
                card = create_white_card()
                card.size_hint_y = None
                card.height = dp(100)
                card.add_widget(Label(text=f'Договор #{agr.id}', font_size=dp(14), bold=True, 
                                     color=THEME['text'], size_hint_y=None, height=dp(24)))
                card.add_widget(Label(text=f'{agr.start_date} - {agr.end_date} | {agr.monthly_fee} руб/мес', 
                                     font_size=dp(12), color=THEME['text_sec'], 
                                     size_hint_y=None, height=dp(24)))
                card.add_widget(Label(text=f'Статус: {agr.status}', font_size=dp(12), 
                                     color=THEME['primary'], size_hint_y=None, height=dp(24)))
                self.content.add_widget(card)
        except Exception as e:
            session.rollback()
            self.content.add_widget(Label(text=f'Ошибка: {e}', color=THEME['danger']))

class FinancesScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'finances'
        layout = BoxLayout(orientation='vertical')
        layout.add_widget(create_top_nav('Финансы'))
        scroll = ScrollView(size_hint=(1, 1), do_scroll_x=False)
        self.content = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(10), size_hint_y=None)
        self.content.bind(minimum_height=self.content.setter('height'))
        scroll.add_widget(self.content)
        layout.add_widget(scroll)
        self.add_widget(layout)
    
    def load_data(self):
        self.content.clear_widgets()
        try:
            user = self.manager.get_screen('home').user
            housings = session.execute(select(Housing).where(Housing.landlord_id == user.id)).scalars().all()
            
            if not housings:
                self.content.add_widget(Label(text='У вас нет объектов', color=THEME['text_sec'], 
                                             halign='center', size_hint_y=None, height=dp(100)))
                return
            
            housing_ids = [h.id for h in housings]
            payments = session.execute(select(Payment).where(Payment.id_housing.in_(housing_ids))).scalars().all()
            
            if not payments:
                self.content.add_widget(Label(text='Платежей пока нет', color=THEME['text_sec'], 
                                             halign='center', size_hint_y=None, height=dp(100)))
                return
            
            total_income = 0
            for h in housings:
                h_payments = [p for p in payments if p.id_housing == h.id]
                if not h_payments:
                    continue
                
                card = create_white_card()
                card.size_hint_y = None
                card.height = dp(100)
                card.add_widget(Label(text=f'Объект: {h.address}', font_size=dp(14), bold=True, 
                                     color=THEME['text'], size_hint_y=None, height=dp(24)))
                
                h_total = sum(p.amount for p in h_payments if p.status == 'completed')
                total_income += h_total
                
                card.add_widget(Label(text=f'Получено: {int(h_total)} руб', font_size=dp(13), 
                                     color=THEME['success'], size_hint_y=None, height=dp(24)))
                card.add_widget(Label(text=f'Платежей: {len(h_payments)}', font_size=dp(12), 
                                     color=THEME['text_sec'], size_hint_y=None, height=dp(24)))
                self.content.add_widget(card)
            
            summary = create_white_card()
            summary.size_hint_y = None
            summary.height = dp(80)
            summary.add_widget(Label(text=f'Общий доход: {int(total_income)} руб', 
                                    font_size=dp(20), bold=True, color=THEME['success'], 
                                    halign='center', size_hint_y=None, height=dp(40)))
            self.content.add_widget(summary)
            
        except Exception as e:
            session.rollback()
            self.content.add_widget(Label(text=f'Ошибка: {e}', color=THEME['danger']))

class TemplatesScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'templates'
        layout = BoxLayout(orientation='vertical')
        layout.add_widget(create_top_nav('Шаблоны'))
        scroll = ScrollView(size_hint=(1, 1), do_scroll_x=False)
        self.content = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(10), size_hint_y=None)
        self.content.bind(minimum_height=self.content.setter('height'))
        scroll.add_widget(self.content)
        layout.add_widget(scroll)
        self.add_widget(layout)
    
    def load_data(self):
        self.content.clear_widgets()
        self.content.add_widget(Label(text='Шаблонов пока нет', color=THEME['text_sec'], 
                                     halign='center', size_hint_y=None, height=dp(100)))

class LawyerConsultationsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'lawyer_consultations'
        layout = BoxLayout(orientation='vertical')
        layout.add_widget(create_top_nav('Консультации'))
        scroll = ScrollView(size_hint=(1, 1), do_scroll_x=False)
        self.content = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(10), size_hint_y=None)
        self.content.bind(minimum_height=self.content.setter('height'))
        scroll.add_widget(self.content)
        layout.add_widget(scroll)
        self.add_widget(layout)
    
    def load_data(self):
        self.content.clear_widgets()
        self.content.add_widget(Label(text='Заявок пока нет', color=THEME['text_sec'], 
                                     halign='center', size_hint_y=None, height=dp(100)))

class LawyerReviewsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'lawyer_reviews'
        layout = BoxLayout(orientation='vertical')
        layout.add_widget(create_top_nav('Отзывы'))
        scroll = ScrollView(size_hint=(1, 1), do_scroll_x=False)
        self.content = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(10), size_hint_y=None)
        self.content.bind(minimum_height=self.content.setter('height'))
        scroll.add_widget(self.content)
        layout.add_widget(scroll)
        self.add_widget(layout)
    
    def load_data(self):
        self.content.clear_widgets()
        self.content.add_widget(Label(text='Отзывов пока нет', color=THEME['text_sec'], 
                                     halign='center', size_hint_y=None, height=dp(100)))

class HatkaApp(App):
    def build(self):
        Window.clearcolor = hex_to_rgba(THEME['bg'])
        sm = ScreenManager()
        sm.add_widget(RoleSelectScreen())
        sm.add_widget(LoginScreen())
        sm.add_widget(HomeScreen())
        sm.add_widget(DetailScreen())
        sm.add_widget(ApplicationScreen())
        sm.add_widget(ProfileScreen())
        sm.add_widget(StudentApplicationsScreen())
        sm.add_widget(FavoritesScreen())
        sm.add_widget(PaymentsScreen())
        sm.add_widget(ConsultationsScreen())
        sm.add_widget(MyObjectsScreen())
        sm.add_widget(LandlordApplicationsScreen())
        sm.add_widget(LandlordContractsScreen())
        sm.add_widget(FinancesScreen())
        sm.add_widget(TemplatesScreen())
        sm.add_widget(LawyerConsultationsScreen())
        sm.add_widget(LawyerReviewsScreen())
        return sm

if __name__ == '__main__':
    HatkaApp().run()
