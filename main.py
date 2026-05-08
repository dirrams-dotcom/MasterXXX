
# Run this once in your python console or temporarily in main.py



from kivy.config import Config
import threading
# Set the window size to a standard mobile resolution (e.g., 360x640)
Config.set('graphics', 'width', '360')
Config.set('graphics', 'height', '640')
Config.set('graphics', 'resizable', '0') # Prevents resizing the window

from email_utils import resend_verification_code_async







from kivy.uix.tabbedpanel import TabbedPanel, TabbedPanelItem
from kivy.core.image import Image as CoreImage
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.dialog import MDDialog
import os, shutil, random, string, webbrowser, qrcode, base64, mimetypes
from io import BytesIO
from kivy.config import Config
from kivy.properties import ObjectProperty
from kivy.properties import ObjectProperty, StringProperty, NumericProperty
# Standard Kivy Layouts/Widgets
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.uix.scrollview import ScrollView  # <--- MAKE SURE THIS IS HERE
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.anchorlayout import AnchorLayout

# KivyMD Components (Since you are building ManaGuru)
from kivymd.app import MDApp
from kivymd.uix.anchorlayout import MDAnchorLayout
from kivymd.uix.card import MDCard
from kivymd.uix.label import MDLabel

from kivy.uix.image import Image



# --- MOBILE WINDOW CONFIG ---
Config.set('graphics', 'width', '360')
Config.set('graphics', 'height', '640')
Config.set('graphics', 'resizable', False)

# CHANGE THIS: Use MDApp instead of App
from kivymd.app import MDApp
from kivymd.uix.anchorlayout import MDAnchorLayout
from kivymd.uix.card import MDCard
from kivymd.uix.label import MDLabel
from kivymd.uix.button import MDRaisedButton, MDFlatButton, MDTextButton
from kivymd.uix.textfield import MDTextField

# Keep your other standard Kivy imports
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.utils import platform
from kivy.metrics import dp
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle, RoundedRectangle, InstructionGroup
from database import Database
from email_utils import send_verification_email_safe, generate_verification_code
import requests
db = Database()

# --- CLOUD UTILITY ---
class CloudSync:
    def __init__(self, url):
        self.url = url

    def verify_and_pull(self, email, password):
        try:
            payload = {
                "action": "login",
                "email": email,
                "password": password
            }
            response = requests.post(self.url, json=payload, timeout=5)
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "success":
                    return data.get("user_data")
            return None
        except Exception as e:
            print(f"Cloud Connection Error: {e}")
            return None
# Line 93 is for Login, Line 94 is for Data. Use your new link for both!

# ---------------------
# Change WEBAPP_URL to CLOUD_URL
CLOUD_URL = "https://script.google.com/macros/s/AKfycbxRJ96Iu3CBT4dwHS0xfNQdwz0m6gU-SBH10iXyXAVwSxgNaQMpYtAOIUzA4eo4otWRPw/exec"
SECRET_KEY = "TutorApp2024!@#"
cloud_sync = CloudSync(CLOUD_URL)



def set_rounded_panel(instance, color=(1, 1, 1, 1), radius=15):
    with instance.canvas.before:
        Color(*color) # This is where it was crashing
        instance.rect = RoundedRectangle(
            pos=instance.pos,
            size=instance.size,
            radius=[radius,]
        )
    instance.bind(pos=update_rect, size=update_rect)

def update_rect(instance, value):
    instance.rect.pos = instance.pos
    instance.rect.size = instance.size





# --- THEME COLORS ---
BG = (0.95, 0.96, 0.99, 1)
PRIMARY = (0.1, 0.5, 0.8, 1)
PURPLE = (0.5, 0.3, 0.8, 1)
SUCCESS = (0.0, 0.65, 0.35, 1)
DANGER = (0.8, 0.2, 0.2, 1)
TEXT = (0.1, 0.1, 0.1, 1)
MUTED = (0.45, 0.45, 0.45, 1)
CARD = (1, 1, 1, 1)
SOFT_CARD = (0.98, 0.985, 1, 1)

Window.clearcolor = BG

# --- KEYBOARD FIX FOR ANDROID ---
if platform == 'android':
    from jnius import autoclass
    from android import activity

    Window.softinput_mode = 'resize'  # Keep forms visible when the keyboard opens
else:
    autoclass = None


# --- MODERN UI HELPERS ---
def themed_input(hint, pwd=False):
    return TextInput(
        hint_text=hint, password=pwd, multiline=False,
        size_hint_y=None, height=dp(52), font_size='15sp',
        background_normal="", background_active="",
        background_color=(1, 1, 1, 1),
        foreground_color=TEXT,
        hint_text_color=(0.45, 0.45, 0.45, 1),
        cursor_color=PRIMARY,
        padding=[dp(14), dp(15), dp(14), dp(12)]
    )


def themed_button(text, color=PRIMARY, h=55):
    btn = Button(text=text, size_hint_y=None, height=dp(h), background_normal="", background_color=(0, 0, 0, 0),
                 color=(1, 1, 1, 1), bold=True, font_size='15sp')
    with btn.canvas.before:
        Color(*color)
        btn.rect = RoundedRectangle(pos=btn.pos, size=btn.size, radius=[dp(12), ])
    btn.bind(pos=lambda i, v: setattr(btn.rect, 'pos', i.pos), size=lambda i, v: setattr(btn.rect, 'size', i.size))
    return btn


def set_rounded_panel(widget, color=(1, 1, 1, 1), r=15):
    with widget.canvas.before:
        Color(*color)
        widget.bg_rect = RoundedRectangle(pos=widget.pos, size=widget.size, radius=[dp(r), ])
    widget.bind(pos=lambda i, v: setattr(widget.bg_rect, 'pos', i.pos),
                size=lambda i, v: setattr(widget.bg_rect, 'size', i.size))


def show_popup(title, message):
    c = BoxLayout(orientation='vertical', padding=20, spacing=15);
    set_rounded_panel(c)
    c.add_widget(Label(text=message, color=(0, 0, 0, 1), halign='center', markup=True, text_size=(dp(280), None),
                       font_size='16sp'))
    ok = themed_button("OK", PRIMARY, 50);
    ok.bind(on_press=lambda x: p.dismiss());
    c.add_widget(ok)
    p = Popup(title=title, content=c, size_hint=(0.85, 0.5));
    p.open()


def pick_value(data, *keys, default=""):
    for key in keys:
        value = data.get(key)
        if value not in (None, ""):
            return value
    return default


def build_id_payload(path):
    if not path or not os.path.exists(path):
        return {}

    try:
        size = os.path.getsize(path)
        if size > 5 * 1024 * 1024:
            print(f"ID file too large for cloud payload: {size} bytes")
            return {}

        with open(path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode("ascii")

        mime_type, _encoding = mimetypes.guess_type(path)
        return {
            "aadhar_filename": os.path.basename(path),
            "aadhar_mime": mime_type or "application/octet-stream",
            "aadhar_data": encoded,
        }
    except Exception as e:
        print(f"ID payload error: {e}")
        return {}


def sync_student_profile_to_local(data):
    email = pick_value(data, "email", "Email")
    if not email:
        return
    db.execute(
        "INSERT OR REPLACE INTO student_profiles (email, name, phone, house_no, street, landmark, area, city, pincode, class, subjects, aadhar_path, status) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (
            email,
            pick_value(data, "name", "Name", "full_name", "Full Name"),
            pick_value(data, "phone", "Phone"),
            pick_value(data, "house_no", "House No", "hno"),
            pick_value(data, "street", "Street"),
            pick_value(data, "landmark", "Landmark"),
            pick_value(data, "area", "Area"),
            pick_value(data, "city", "City"),
            pick_value(data, "pincode", "Pincode", "pin"),
            pick_value(data, "class", "Class", "standard", "Standard"),
            pick_value(data, "subjects", "Subjects", "subject", "Subject"),
            pick_value(data, "aadhar_path", "Aadhar Path", "id_path"),
            pick_value(data, "status", "Status", default="approved"),
        )
    )


def sync_tutor_profile_to_local(data):
    email = pick_value(data, "email", "Email")
    if not email:
        return
    db.execute(
        "INSERT OR REPLACE INTO tutor_profiles (email, name, phone, area, city, landmark, house_no, street, pincode, subjects, qualification, experience, tuition_mode, aadhar_path, status) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (
            email,
            pick_value(data, "name", "Name", "full_name", "Full Name"),
            pick_value(data, "phone", "Phone"),
            pick_value(data, "area", "Area"),
            pick_value(data, "city", "City"),
            pick_value(data, "landmark", "Landmark"),
            pick_value(data, "house_no", "House No", "hno"),
            pick_value(data, "street", "Street"),
            pick_value(data, "pincode", "Pincode", "pin"),
            pick_value(data, "subjects", "Subjects", "subject", "Subject"),
            pick_value(data, "qualification", "Qualification"),
            pick_value(data, "experience", "Experience"),
            pick_value(data, "tuition_mode", "mode", "Mode", "Tuition Mode"),
            pick_value(data, "aadhar_path", "Aadhar Path", "id_path"),
            pick_value(data, "status", "Status", default="approved"),
        )
    )


# ==========================================
# 1. BASE CLASSES (Parent logic)
# ==========================================

class BaseForm(Screen):
    user_email = ""
    aadhar_path = ""

    def trigger_picker(self, _instance):
        if platform == 'android':
            try:
                Intent = autoclass('android.content.Intent')
                intent = Intent(Intent.ACTION_GET_CONTENT)
                intent.setType("*/*");
                intent.addCategory(Intent.CATEGORY_OPENABLE)
                activity.bind(on_activity_result=self.on_file_result)
                autoclass('org.kivy.android.PythonActivity').mActivity.startActivityForResult(intent, 1001)
            except Exception as e:
                show_popup("Error", str(e))
        else:
            from kivy.uix.filechooser import FileChooserIconView
            c = BoxLayout(orientation='vertical', padding=10);
            fc = FileChooserIconView(path=os.path.expanduser("~"), filters=['*.jpg', '*.pdf', '*.png'])
            btn = themed_button("SELECT FILE", SUCCESS);
            c.add_widget(fc);
            c.add_widget(btn)
            p = Popup(title="Choose File", content=c, size_hint=(0.9, 0.9));
            btn.bind(on_press=lambda x: [self.handle_pc_file(fc.selection), p.dismiss()]);
            p.open()

    def on_file_result(self, req, res, intent):
        if req != 1001 or not intent: return
        try:
            uri = intent.getData();
            dest_dir = os.path.join(App.get_running_app().user_data_dir, "uploads")
            if not os.path.exists(dest_dir): os.makedirs(dest_dir)
            path = os.path.join(dest_dir, f"id_{random.randint(100, 999)}.pdf")
            stream = autoclass('org.kivy.android.PythonActivity').mActivity.getContentResolver().openInputStream(uri)
            with open(path, 'wb') as f:
                buf = bytearray(1024 * 1024)
                while True:
                    read = stream.read(buf);
                    if read <= 0: break
                    f.write(buf[:read])
            stream.close();
            self.aadhar_path = path;
            self.doc_lbl.text = "✓ ID Loaded";
            self.doc_lbl.color = SUCCESS
        except:
            show_popup("Error", "Could not load file.")

    def handle_pc_file(self, sel):
        if sel:
            dest = os.path.join(os.getcwd(), "uploads")
            if not os.path.exists(dest): os.makedirs(dest)
            path = os.path.join(dest, os.path.basename(sel[0]));
            shutil.copy2(sel[0], path)
            self.aadhar_path = path;
            self.doc_lbl.text = "✓ ID Loaded";
            self.doc_lbl.color = SUCCESS



class BasePortal(Screen):
    user_email = ""

    def group_request_key(self, parent_email, apartment, class_name, subjects=""):
        raw_key = "_".join([str(parent_email or ""), str(apartment or ""), str(class_name or ""), str(subjects or "")])
        for bad_char in [".", "#", "$", "/", "[", "]", "@", " "]:
            raw_key = raw_key.replace(bad_char, "_")
        return raw_key

    def group_request_matches(self, req, query):
        query = str(query or "").strip().lower()
        if not query:
            return True
        haystack = " ".join([
            str(req.get("apartment") or ""),
            str(req.get("address") or ""),
            str(req.get("area") or ""),
            str(req.get("class_name") or ""),
            str(req.get("subjects") or ""),
            str(req.get("requester_role") or "")
        ]).lower()
        return query in haystack

    def merge_group_requests(self, cloud_requests, local_requests):
        merged = {}
        if isinstance(cloud_requests, dict):
            source = cloud_requests.values()
        else:
            source = cloud_requests or []

        for req in list(source) + list(local_requests or []):
            if not isinstance(req, dict):
                continue
            key = self.group_request_key(
                req.get("parent_email") or "",
                req.get("apartment") or "",
                req.get("class_name") or "",
                req.get("subjects") or ""
            )
            merged[key] = req
        return list(merged.values())

    def get_user_role(self):
        user = db.query("SELECT role FROM users WHERE email=?", (self.user_email,), True)
        return str(user.get('role') or 'student').lower() if user else 'student'

    def sync_cloud_credits(self):
        role = self.get_user_role()
        profile_table = "tutor_profiles" if role == "tutor" else "student_profiles"
        cloud_user = db.get_all_from_cloud("users").get(self.user_email.replace('.', '_'), {})
        cloud_profile = db.get_all_from_cloud(profile_table).get(self.user_email.replace('.', '_'), {})

        credits = None
        group_request_credits = None
        if isinstance(cloud_user, dict) and cloud_user.get("group_request_credits") is not None:
            try:
                group_request_credits = int(cloud_user.get("group_request_credits"))
            except (TypeError, ValueError):
                group_request_credits = None
        for source in (cloud_user, cloud_profile):
            if isinstance(source, dict) and source.get("credits") is not None:
                try:
                    credits = int(source.get("credits"))
                    break
                except (TypeError, ValueError):
                    pass

        if credits is not None:
            updated = db.query("UPDATE users SET credits=? WHERE email=?", (credits, self.user_email))
            if not updated:
                db.query(
                    "INSERT INTO users (email, password, role, is_verified, credits) VALUES (?, '', ?, 1, ?)",
                    (self.user_email, role, credits)
                )
        if group_request_credits is not None:
            db.query(
                "UPDATE users SET group_request_credits=? WHERE email=?",
                (group_request_credits, self.user_email)
            )

    def update_credits(self):
        self.sync_cloud_credits()
        u = db.query("SELECT credits FROM users WHERE email=?", (self.user_email,), True)
        if hasattr(self, 'c_lbl'): self.c_lbl.text = f"{u['credits'] if u else 0}"

    def contact_cloud_key(self, target_email, target_name):
        owner = self.user_email.replace('.', '_').replace('@', '_')
        target = str(target_email or target_name or "contact").replace('.', '_').replace('@', '_').replace(' ', '_')
        return f"{owner}_{target}"

    def save_unlocked_contact_cloud(self, contact):
        contact = dict(contact or {})
        contact["user_email"] = self.user_email
        cloud_key = self.contact_cloud_key(contact.get("target_email"), contact.get("target_name"))
        db.save_to_cloud("credit_usage_log", cloud_key, contact)

    def sync_unlocked_contacts_from_cloud(self):
        cloud_logs = db.get_all_from_cloud("credit_usage_log")
        if not isinstance(cloud_logs, dict):
            return

        for _key, log in cloud_logs.items():
            if not isinstance(log, dict) or log.get("user_email") != self.user_email:
                continue

            target_email = str(log.get("target_email") or "")
            target_name = str(log.get("target_name") or "Unknown")
            existing = db.query(
                "SELECT id FROM credit_usage_log WHERE user_email=? AND (target_email=? OR target_name=?)",
                (self.user_email, target_email, target_name),
                True
            )

            if existing:
                db.query(
                    "UPDATE credit_usage_log SET target_email=?, target_name=?, target_phone=?, target_area=?, target_landmark=? WHERE id=?",
                    (
                        target_email,
                        target_name,
                        log.get("target_phone"),
                        log.get("target_area"),
                        log.get("target_landmark"),
                        existing.get("id")
                    )
                )
            else:
                db.query(
                    "INSERT INTO credit_usage_log (user_email, target_email, target_name, target_phone, target_area, target_landmark) VALUES (?,?,?,?,?,?)",
                    (
                        self.user_email,
                        target_email,
                        target_name,
                        log.get("target_phone"),
                        log.get("target_area"),
                        log.get("target_landmark")
                    )
                )

    def enrich_unlocked_contact(self, contact):
        contact = dict(contact or {})
        name = str(contact.get('target_name') or contact.get('name') or '').strip()
        email = str(contact.get('target_email') or contact.get('email') or '').strip()

        has_details = (
            contact.get('target_phone')
            and contact.get('target_area')
            and contact.get('target_landmark')
        )
        if has_details:
            return contact

        for table in ("student_profiles", "tutor_profiles"):
            profile = {}
            if email:
                profile = db.query(f"SELECT * FROM {table} WHERE email=?", (email,), True)
            if not profile and name:
                profile = db.query(f"SELECT * FROM {table} WHERE LOWER(name)=?", (name.lower(),), True)

            if profile:
                contact['target_email'] = contact.get('target_email') or profile.get('email')
                contact['target_name'] = contact.get('target_name') or profile.get('name')
                contact['target_phone'] = contact.get('target_phone') or profile.get('phone')
                contact['target_area'] = contact.get('target_area') or profile.get('area')
                contact['target_landmark'] = contact.get('target_landmark') or profile.get('landmark')

                db.query(
                    "UPDATE credit_usage_log SET target_email=?, target_name=?, target_phone=?, target_area=?, target_landmark=? WHERE id=?",
                    (
                        contact.get('target_email'),
                        contact.get('target_name'),
                        contact.get('target_phone'),
                        contact.get('target_area'),
                        contact.get('target_landmark'),
                        contact.get('id')
                    )
                )
                self.save_unlocked_contact_cloud(contact)
                break

        return contact

    def handle_req(self, t):
        raw_name = t.get('name')
        safe_name = str(raw_name) if raw_name else "Unknown"
        target_email = str(t.get('email') or safe_name)
        safe_phone = str(t.get('phone') or 'N/A')
        safe_area = str(t.get('area') or 'N/A')
        safe_landmark = str(t.get('landmark') or 'N/A')

        unlocked = db.query(
            "SELECT * FROM credit_usage_log WHERE user_email=? AND (target_email=? OR target_name=?)",
            (self.user_email, target_email, safe_name),
            True
        )
        if unlocked:
            unlocked = self.enrich_unlocked_contact(unlocked)
            show_popup(
                "Contact Details",
                f"[b]CONTACT INFO[/b]\n"
                f"Name: {str(unlocked.get('target_name') or safe_name).upper()}\n"
                f"Phone: {unlocked.get('target_phone') or safe_phone}\n"
                f"Area: {unlocked.get('target_area') or safe_area}\n"
                f"Landmark: {unlocked.get('target_landmark') or safe_landmark}"
            )
            return

        # 1. Fetch user credits
        u = db.query("SELECT credits FROM users WHERE email=?", (self.user_email,), True)

        # Ensure u exists and credits is not None before comparing
        user_credits = u.get('credits') if u else 0

        if user_credits and user_credits > 0:
            # 3. Process the transaction
            db.query("UPDATE users SET credits = credits - 1 WHERE email=?", (self.user_email,))
            remaining_credits = user_credits - 1
            role = self.get_user_role()
            profile_table = "tutor_profiles" if role == "tutor" else "student_profiles"
            db.save_to_cloud("users", self.user_email, {"credits": remaining_credits, "role": role})
            db.save_to_cloud(profile_table, self.user_email, {"credits": remaining_credits})

            # Log the usage using the safe name
            db.query(
                "UPDATE credit_usage_log SET target_email=?, target_phone=?, target_area=?, target_landmark=? WHERE user_email=? AND target_name=?",
                (target_email, safe_phone, safe_area, safe_landmark, self.user_email, safe_name)
            )
            db.query(
                "INSERT INTO credit_usage_log (user_email, target_email, target_name, target_phone, target_area, target_landmark) VALUES (?,?,?,?,?,?)",
                (self.user_email, target_email, safe_name, safe_phone, safe_area, safe_landmark)
            )
            self.save_unlocked_contact_cloud({
                "target_email": target_email,
                "target_name": safe_name,
                "target_phone": safe_phone,
                "target_area": safe_area,
                "target_landmark": safe_landmark
            })

            # 4. Show popup with safe UPPERCASE name
            # This prevents the AttributeError: 'NoneType' object has no attribute 'upper'
            show_popup(
                "Unlocked",
                f"[b]CONTACT INFO[/b]\n"
                f"Name: {safe_name.upper()}\n"
                f"Phone: {safe_phone}\n"
                f"Area: {safe_area}\n"
                f"Landmark: {safe_landmark}"
            )

            # 5. Refresh UI
            self.update_credits()
        else:
            # Fallback to payment screen if credits are 0 or None
            target_name = t.get('name') or "this contact"
            self.show_pay(target_name)

    def show_pay(self, name):
        self.payment_amount = 100
        self.payment_package = "contact_credits"
        # Main container for the payment popup
        c = MDBoxLayout(orientation='vertical', padding="20dp", spacing="15dp")

        # Text instruction
        c.add_widget(MDLabel(
            text=f"Scan to Pay Rs.100 for {name.upper()}",
            halign='center',
            font_style="Subtitle1"
        ))

        # QR Code logic (Keeping your existing logic)
        upi_data = "upi://pay?pa=dir.rams@ybl&pn=MyGuru&am=100&cu=INR"
        qr = qrcode.QRCode(version=1, box_size=10, border=2)
        qr.add_data(upi_data)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")

        # Convert to texture (Your existing method)
        buffer = BytesIO()
        img.save(buffer, format='PNG')
        buffer.seek(0)
        core_img = CoreImage(buffer, ext='png')
        qr_widget = Image(texture=core_img.texture, size_hint_y=None, height="200dp")
        c.add_widget(qr_widget)

        # Input for Transaction ID
        self.txn = MDTextField(
            hint_text="Enter Transaction ID",
            mode="rectangle"  # <--- Use this for KivyMD 1.2.0
        )

        # Action Buttons
        layout = MDBoxLayout(orientation="vertical", spacing="12dp", size_hint_y=None)
        layout.bind(minimum_height=layout.setter('height'))

        # 2. Add the elements in order
        layout.add_widget(MDLabel(text=f"Scan to Pay Rs.100 for {name}", halign="center"))

        # Add the QR Image
        qr_widget = Image(texture=core_img.texture, size_hint_y=None, height="200dp")
        layout.add_widget(qr_widget)

        # 3. Create AND ADD the text field
        self.txn = MDTextField(
            hint_text="Enter Transaction ID",
            mode="rectangle"  # Fixed from 'outline'
        )
        layout.add_widget(self.txn)  # <--- THIS IS THE MISSING STEP

        # 4. Open the Dialog
        self.dialog = MDDialog(
            title="Secure Payment",
            type="custom",
            content_cls=layout,  # This tells the dialog to show your layout
            buttons=[
                MDFlatButton(text="CANCEL", on_release=lambda x: self.dialog.dismiss()),
                MDRaisedButton(text="I HAVE PAID", on_release=self.verify_pay)
            ],
        )
        self.dialog.open()

    def show_group_pay(self):
        self.payment_amount = 1000
        self.payment_package = "group_requests"
        upi_data = "upi://pay?pa=dir.rams@ybl&pn=MyGuru&am=1000&cu=INR"
        qr = qrcode.QRCode(version=1, box_size=10, border=2)
        qr.add_data(upi_data)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")

        buffer = BytesIO()
        img.save(buffer, format='PNG')
        buffer.seek(0)
        core_img = CoreImage(buffer, ext='png')

        layout = MDBoxLayout(orientation="vertical", spacing="12dp", size_hint_y=None)
        layout.bind(minimum_height=layout.setter('height'))
        layout.add_widget(MDLabel(text="Pay Rs.1000 for 3 group detail asks", halign="center"))
        layout.add_widget(Image(texture=core_img.texture, size_hint_y=None, height="200dp"))

        self.txn = MDTextField(hint_text="Enter Transaction ID", mode="rectangle")
        layout.add_widget(self.txn)

        self.dialog = MDDialog(
            title="Group Tuition Package",
            type="custom",
            content_cls=layout,
            buttons=[
                MDFlatButton(text="CANCEL", on_release=lambda x: self.dialog.dismiss()),
                MDRaisedButton(text="I HAVE PAID", on_release=self.verify_pay)
            ],
        )
        self.dialog.open()

    def verify_pay(self, instance):  # Changed name to match your button and added 'instance'
        utr_number = self.txn.text.strip()

        if len(utr_number) < 5:
            # Using a simple print or your show_popup utility
            print("Error: Please enter a valid Transaction ID")
            return

        # 1. Save to Local SQLite (tutor_ap1.db)
        # This keeps a record on the user's phone
        amount = getattr(self, "payment_amount", 100)
        package_type = getattr(self, "payment_package", "contact_credits")
        db.query("INSERT INTO credit_purchases (user_email, amount, utr, package_type, status) VALUES (?, ?, ?, ?, 'pending')",
                 (self.user_email, amount, utr_number, package_type))

        # 2. SAVE TO FIREBASE (Cloud Sync)
        # This allows the Admin to see the 'pending' status in their dashboard
        request_data = {
            "email": self.user_email,
            "role": self.get_user_role(),
            "amount": amount,
            "package_type": package_type,
            "utr": utr_number,
            "status": "pending"
        }

        try:
            # Your existing cloud save logic...
            cloud_key = f"{self.user_email.replace('.', '_')}_{package_type}_{utr_number}"
            db.save_to_cloud("credit_purchases", cloud_key, request_data)

            # 1. Dismiss the payment dialog first
            self.dialog.dismiss()

            # 2. Show the Success Confirmation
            self.success_dialog = MDDialog(
                title="Request Sent",
                text="Your payment details have been submitted successfully! The admin will verify your transaction and update your credits shortly.",
                buttons=[
                    MDRaisedButton(
                        text="OK",
                        on_release=lambda x: self.success_dialog.dismiss()
                    )
                ],
            )
            self.success_dialog.open()

        except Exception as e:
            # Show an error dialog if sync fails
            self.error_dialog = MDDialog(
                title="Sync Error",
                text=f"Failed to reach the cloud: {str(e)}\nPlease check your internet connection.",
                buttons=[MDFlatButton(text="RETRY", on_release=lambda x: self.error_dialog.dismiss())],
            )
            self.error_dialog.open()

    def process_pay_req(self, popup):
        if not self.txn.text: return
        db.query("INSERT INTO credit_purchases (user_email, amount, utr, status) VALUES (?,100,?, 'pending')",
                 (self.user_email, self.txn.text))
        popup.dismiss();
        show_popup("Sent", "Admin will approve soon")

    def show_messages(self):
        c = BoxLayout(orientation='vertical', padding=15, spacing=10);
        set_rounded_panel(c)
        gl = GridLayout(cols=1, spacing=10, size_hint_y=None);
        gl.bind(minimum_height=gl.setter('height'))
        role = self.get_user_role()
        has_messages = False

        cloud_interest = db.get_all_from_cloud("group_tuition_interest")
        if isinstance(cloud_interest, dict):
            for _key, item in cloud_interest.items():
                if not isinstance(item, dict):
                    continue
                is_my_group_message = (
                    item.get("parent_email") == self.user_email
                    or item.get("tutor_email") == self.user_email
                )
                if not is_my_group_message:
                    continue

                request_key = item.get("request_key") or ""
                tutor_email = item.get("tutor_email") or ""
                existing = db.query(
                    "SELECT id FROM group_tuition_interest WHERE request_key=? AND tutor_email=?",
                    (request_key, tutor_email),
                    True
                )
                params = (
                    request_key,
                    item.get("parent_email") or "",
                    tutor_email,
                    item.get("tutor_name") or "Tutor",
                    item.get("tutor_phone") or "",
                    item.get("tutor_area") or "",
                    item.get("message") or "Interested to teach this group",
                    item.get("status") or "interested"
                )
                if existing:
                    db.query(
                        "UPDATE group_tuition_interest SET parent_email=?, tutor_name=?, tutor_phone=?, tutor_area=?, message=?, status=? WHERE id=?",
                        (params[1], params[3], params[4], params[5], params[6], params[7], existing.get("id"))
                    )
                else:
                    db.query(
                        "INSERT INTO group_tuition_interest (request_key, parent_email, tutor_email, tutor_name, tutor_phone, tutor_area, message, status) VALUES (?,?,?,?,?,?,?,?)",
                        params
                    )

        group_msgs = db.query(
            "SELECT * FROM group_tuition_interest WHERE parent_email=? OR tutor_email=? ORDER BY created_at DESC",
            (self.user_email, self.user_email)
        )

        if group_msgs:
            has_messages = True
            seen_group_msgs = set()
            for item in group_msgs:
                msg_key = f"{item.get('request_key')}_{item.get('tutor_email')}"
                if msg_key in seen_group_msgs:
                    continue
                seen_group_msgs.add(msg_key)

                request_title = str(item.get('request_key') or 'Group request').replace("_", " ")
                am_request_owner = item.get('parent_email') == self.user_email
                if am_request_owner:
                    asker_email = item.get('tutor_email') or ""
                    actor_table = "student_profiles" if role == "tutor" else "tutor_profiles"
                    actor_profile = db.query(
                        f"SELECT name, phone, area FROM {actor_table} WHERE email=?",
                        (asker_email,),
                        True
                    )
                    actor_name = item.get('tutor_name') or (actor_profile.get('name') if actor_profile else "") or "User"
                    actor_phone = item.get('tutor_phone') or (actor_profile.get('phone') if actor_profile else "") or "N/A"
                    actor_area = item.get('tutor_area') or (actor_profile.get('area') if actor_profile else "") or "N/A"
                    actor_label = "Student" if role == "tutor" else "Tutor"
                    msg_text = (
                        f"{actor_label} Asked Your Group Details\n"
                        f"{actor_label}: {actor_name}\n"
                        f"Phone: {actor_phone}\n"
                        f"Area: {actor_area}\n"
                        f"Request: {request_title}\n"
                        f"Status: {item.get('status') or 'interested'}\n"
                        f"Date: {str(item.get('created_at') or '')[:10]}"
                    )
                else:
                    owner_email = item.get('parent_email') or ""
                    owner_table = "tutor_profiles" if role == "student" else "student_profiles"
                    owner_profile = db.query(
                        f"SELECT name, phone, area FROM {owner_table} WHERE email=?",
                        (owner_email,),
                        True
                    )
                    owner_name = owner_profile.get('name') if owner_profile else owner_email
                    owner_phone = item.get('parent_phone') or (owner_profile.get('phone') if owner_profile else "") or "N/A"
                    owner_area = owner_profile.get('area') if owner_profile else "N/A"
                    owner_label = "Tutor" if role == "student" else "Student/Parent"
                    msg_text = (
                        "You Asked Group Details\n"
                        f"{owner_label}: {owner_name or owner_email or 'N/A'}\n"
                        f"Phone: {owner_phone}\n"
                        f"Area: {owner_area or 'N/A'}\n"
                        f"Request: {request_title}"
                    )

                row = BoxLayout(size_hint_y=None, height=dp(130), padding=5);
                set_rounded_panel(row, (0.9, 0.95, 1, 1))
                row.add_widget(Label(
                    text=msg_text,
                    color=(0, 0, 0, 1),
                    halign='left',
                    valign='middle',
                    text_size=(Window.width - dp(90), None)
                ));
                gl.add_widget(row)

        self.sync_unlocked_contacts_from_cloud()
        logs = db.query("SELECT * FROM credit_usage_log WHERE user_email=? ORDER BY date DESC", (self.user_email,))
        if logs:
            has_messages = True
            shown_contacts = set()
            for l in logs:
                l = self.enrich_unlocked_contact(l)
                contact_key = str(l.get('target_email') or l.get('target_name') or '').lower().strip()
                if contact_key in shown_contacts:
                    continue
                shown_contacts.add(contact_key)

                row = BoxLayout(size_hint_y=None, height=dp(125), padding=5);
                set_rounded_panel(row, (0.9, 1, 0.9, 1))
                row.add_widget(Label(
                    text=(
                        f"Unlocked: {l.get('target_name') or 'Unknown'}\n"
                        f"Phone: {l.get('target_phone') or 'N/A'}\n"
                        f"Area: {l.get('target_area') or 'N/A'}\n"
                        f"Landmark: {l.get('target_landmark') or 'N/A'}\n"
                        f"Date: {str(l.get('date') or '')[:10]}"
                    ),
                    color=(0, 0, 0, 1),
                    halign='left',
                    valign='middle',
                    text_size=(Window.width - dp(90), None)
                ));
                gl.add_widget(row)
        if not has_messages:
            gl.add_widget(Label(text="No history found.", color=MUTED))
        sc = ScrollView();
        sc.add_widget(gl);
        c.add_widget(sc)
        btn = themed_button("CLOSE", DANGER, 45);
        p = Popup(title="Messages", content=c, size_hint=(0.9, 0.8))
        btn.bind(on_press=p.dismiss);
        c.add_widget(btn);
        p.open()

    def show_offers(self, r):
        c = BoxLayout(orientation='vertical', padding=15, spacing=10);
        set_rounded_panel(c)
        gl = GridLayout(cols=1, spacing=10, size_hint_y=None);
        gl.bind(minimum_height=gl.setter('height'))

        cloud_msgs = db.get_all_from_cloud("admin_broadcasts")
        if isinstance(cloud_msgs, dict):
            for _key, msg in cloud_msgs.items():
                if not isinstance(msg, dict):
                    continue
                if msg.get("target_role") != r:
                    continue
                db.query(
                    "INSERT OR IGNORE INTO admin_broadcasts (id, target_role, message_text, created_at) VALUES (?, ?, ?, ?)",
                    (
                        msg.get("id"),
                        msg.get("target_role"),
                        msg.get("message_text"),
                        msg.get("created_at"),
                    )
                )

        msgs = db.query("SELECT * FROM admin_broadcasts WHERE target_role=? ORDER BY created_at DESC", (r,))
        if msgs:
            for m in msgs:
                row = BoxLayout(size_hint_y=None, height=dp(80), padding=10);
                set_rounded_panel(row, (0.9, 0.9, 1, 1))
                row.add_widget(Label(text=m['message_text'], color=(0, 0, 0, 1), text_size=(dp(250), None)));
                gl.add_widget(row)
        else:
            gl.add_widget(Label(text="No announcements.", color=MUTED))
        sc = ScrollView();
        sc.add_widget(gl);
        c.add_widget(sc)
        btn = themed_button("CLOSE", DANGER, 45);
        p = Popup(title="Admin Offers", content=c, size_hint=(0.9, 0.8))
        btn.bind(on_press=p.dismiss);
        c.add_widget(btn);
        p.open()

    def submit_group_tuition_request(self, popup, fields):
        role = self.get_user_role()
        name = fields["name"].text.strip()
        apartment = fields["apartment"].text.strip()
        address = fields["address"].text.strip()
        area = fields["area"].text.strip()
        class_name = fields["class_name"].text.strip()
        subjects = fields["subjects"].text.strip()
        student_count = fields["student_count"].text.strip() or "1"
        budget = fields["budget"].text.strip()
        notes = fields["notes"].text.strip()
        experience = fields["experience"].text.strip()

        required = [name, address, area, class_name, subjects]
        if role == "tutor":
            required.append(experience)
        if not all(required):
            show_popup("Missing", "Please fill name, address, area, class, subjects and experience if tutor.")
            return
        if experience and not experience.isdigit():
            show_popup("Invalid", "Experience must be a number.")
            return

        try:
            count = max(1, int(student_count))
        except ValueError:
            show_popup("Invalid", "Students count must be a number.")
            return
        profile_table = "tutor_profiles" if role == "tutor" else "student_profiles"
        profile = db.query(f"SELECT phone FROM {profile_table} WHERE email=?", (self.user_email,), True)
        contact_phone = profile.get("phone") if profile else ""

        request_data = {
            "parent_email": self.user_email,
            "parent_name": name,
            "requester_role": role,
            "phone": contact_phone,
            "apartment": apartment,
            "address": address,
            "area": area,
            "class_name": class_name,
            "subjects": subjects,
            "experience": experience,
            "student_count": count,
            "budget": budget,
            "notes": notes,
            "status": "open"
        }

        cloud_key = self.group_request_key(self.user_email, apartment, class_name, subjects)

        cloud_ok = db.save_to_cloud("group_tuition_requests", cloud_key, request_data)
        if not cloud_ok:
            show_popup("Network Error", "Could not send group request to tutors. Please check internet and try again.")
            return

        db.query(
            "INSERT INTO group_tuition_requests (parent_email, parent_name, requester_role, phone, apartment, address, area, class_name, subjects, experience, student_count, budget, notes, status) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (self.user_email, name, role, contact_phone, apartment, address, area, class_name, subjects, experience, count, budget, notes, "open")
        )

        popup.dismiss()
        show_popup("Sent", "Group request posted in the Group Request Portal.")

    def show_group_tuition_form(self):
        role = self.get_user_role()
        profile_table = "tutor_profiles" if role == "tutor" else "student_profiles"
        if role == "tutor":
            profile = db.query("SELECT name, phone, area, city, landmark, experience FROM tutor_profiles WHERE email=?", (self.user_email,), True)
        else:
            profile = db.query("SELECT name, phone, area, city, landmark FROM student_profiles WHERE email=?", (self.user_email,), True)
        c = BoxLayout(orientation='vertical', padding=15, spacing=8)
        set_rounded_panel(c)
        address_default = ", ".join([v for v in [
            profile.get("landmark") if profile else "",
            profile.get("city") if profile else ""
        ] if v])
        fields = {
            "name": themed_input("Tutor Name" if role == "tutor" else "Parent Name"),
            "experience": themed_input("Experience Years"),
            "address": themed_input("Address Details"),
            "apartment": themed_input("Apartment / Society / Locality"),
            "area": themed_input("Area"),
            "class_name": themed_input("Classes You Teach" if role == "tutor" else "Class / Grade"),
            "subjects": themed_input("Subjects"),
            "student_count": themed_input("Batch Size" if role == "tutor" else "Number of Students"),
            "budget": themed_input("Fee / Budget"),
            "notes": themed_input("Timing / Notes")
        }
        fields["experience"].input_filter = "int"
        fields["name"].text = profile.get("name") if profile else ""
        fields["area"].text = profile.get("area") if profile else ""
        profile_experience = str(profile.get("experience") or "") if role == "tutor" and profile else ""
        fields["experience"].text = profile_experience if profile_experience.isdigit() else ""
        fields["address"].text = address_default
        for field in fields.values():
            c.add_widget(field)

        btns = GridLayout(cols=2, size_hint_y=None, height=dp(50), spacing=8)
        submit = themed_button("SEND", SUCCESS, 45)
        close = themed_button("CLOSE", DANGER, 45)
        popup = Popup(title="Group Tuition Request", content=c, size_hint=(0.92, 0.9))
        submit.bind(on_press=lambda x: self.submit_group_tuition_request(popup, fields))
        close.bind(on_press=popup.dismiss)
        btns.add_widget(submit)
        btns.add_widget(close)
        c.add_widget(btns)
        popup.open()

    def sync_group_requests_from_cloud(self):
        cloud_requests = db.get_all_from_cloud("group_tuition_requests")
        if not isinstance(cloud_requests, dict):
            return []

        synced = []
        for _key, req in cloud_requests.items():
            if not isinstance(req, dict):
                continue
            if str(req.get("status") or "open").lower() not in ("open", "pending"):
                continue
            req = dict(req)
            req["status"] = "open"
            req["phone"] = ""
            parent_email = req.get("parent_email") or ""
            apartment = req.get("apartment") or ""
            class_name = req.get("class_name") or ""
            synced.append(req)
            existing = db.query(
                "SELECT id FROM group_tuition_requests WHERE parent_email=? AND apartment=? AND class_name=?",
                (parent_email, apartment, class_name),
                True
            )
            try:
                count = int(req.get("student_count") or 1)
            except (TypeError, ValueError):
                count = 1

            if existing:
                db.query(
                    "UPDATE group_tuition_requests SET parent_name=?, requester_role=?, phone=?, apartment=?, address=?, area=?, class_name=?, subjects=?, experience=?, student_count=?, budget=?, notes=?, status=? WHERE id=?",
                    (
                        req.get("parent_name") or "Parent",
                        req.get("requester_role") or "student",
                        req.get("phone") or "",
                        apartment,
                        req.get("address") or "",
                        req.get("area") or "",
                        class_name,
                        req.get("subjects") or "",
                        req.get("experience") or "",
                        count,
                        req.get("budget") or "",
                        req.get("notes") or "",
                        "open",
                        existing.get("id")
                    )
                )
            else:
                db.query(
                    "INSERT INTO group_tuition_requests (parent_email, parent_name, requester_role, phone, apartment, address, area, class_name, subjects, experience, student_count, budget, notes, status) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                    (
                        parent_email,
                        req.get("parent_name") or "Parent",
                        req.get("requester_role") or "student",
                        req.get("phone") or "",
                        apartment,
                        req.get("address") or "",
                        req.get("area") or "",
                        class_name,
                        req.get("subjects") or "",
                        req.get("experience") or "",
                        count,
                        req.get("budget") or "",
                        req.get("notes") or "",
                        "open"
                    )
                )
        return synced

    def show_group_requests(self):
        current_role = self.get_user_role()
        cloud_requests = self.sync_group_requests_from_cloud()
        c = BoxLayout(orientation='vertical', padding=15, spacing=10)
        set_rounded_panel(c)

        search = themed_input("Search Locality / Area / Class")
        c.add_widget(search)

        gl = GridLayout(cols=1, spacing=10, size_hint_y=None)
        gl.bind(minimum_height=gl.setter('height'))

        local_requests = db.query("SELECT * FROM group_tuition_requests WHERE LOWER(status) IN ('open', 'pending') ORDER BY created_at DESC")
        requests_data = self.merge_group_requests(cloud_requests, local_requests)

        def render_requests(query=""):
            gl.clear_widgets()
            visible_count = 0
            for req in requests_data:
                if req.get("parent_email") == self.user_email:
                    continue
                requester_role = str(req.get("requester_role") or "student").lower().strip()
                if requester_role == current_role:
                    continue
                if not self.group_request_matches(req, query):
                    continue
                visible_count += 1

                row = BoxLayout(
                    orientation='vertical',
                    size_hint_y=None,
                    height=dp(160),
                    padding=[dp(12), dp(10), dp(12), dp(10)],
                    spacing=dp(8)
                )
                set_rounded_panel(row, CARD, 12)
                row.add_widget(Label(
                    text=(
                        f"[b]{req.get('apartment') or 'Apartment'}[/b] - {req.get('area') or 'N/A'}\n"
                        f"Class: {req.get('class_name') or 'N/A'} | Subjects: {req.get('subjects') or 'N/A'}\n"
                        f"Students: {req.get('student_count') or 1} | Budget: {req.get('budget') or 'Discuss'}\n"
                        f"Posted by: {requester_role.upper()}"
                    ),
                    markup=True,
                    color=TEXT,
                    font_size='13sp',
                    halign='left',
                    valign='top',
                    size_hint_y=None,
                    height=dp(92),
                    text_size=(Window.width - dp(52), None)
                ))
                interested = themed_button("ASK DETAILS", SUCCESS, 40)
                interested.bind(on_press=lambda x, data=req: self.mark_group_interest(data))
                row.add_widget(interested)
                gl.add_widget(row)

            if visible_count == 0:
                gl.add_widget(Label(
                    text="No matching group tuition requests.",
                    color=MUTED,
                    size_hint_y=None,
                    height=dp(60)
                ))

        search.bind(text=lambda i, v: render_requests(v))
        render_requests()

        sc = ScrollView()
        sc.add_widget(gl)
        c.add_widget(sc)
        close = themed_button("CLOSE", DANGER, 45)
        popup = Popup(title="Group Request Portal", content=c, size_hint=(0.92, 0.85))
        close.bind(on_press=popup.dismiss)
        c.add_widget(close)
        popup.open()

    def mark_group_interest(self, req):
        role = self.get_user_role()
        user = db.query("SELECT group_request_credits FROM users WHERE email=?", (self.user_email,), True)
        group_balance = int(user.get("group_request_credits") or 0) if user else 0
        if group_balance <= 0:
            self.show_group_pay()
            return
        requester_role = str(req.get("requester_role") or "student").lower().strip()
        owner_profile_table = "tutor_profiles" if requester_role == "tutor" else "student_profiles"
        owner_label = "Tutor" if requester_role == "tutor" else "Student/Parent"
        owner_profile = db.query(
            f"SELECT phone FROM {owner_profile_table} WHERE email=?",
            (req.get("parent_email") or "",),
            True
        )
        owner_phone = req.get("phone") or (owner_profile.get("phone") if owner_profile else "") or "N/A"

        def group_request_detail_text(remaining=None):
            details = (
                f"{owner_label}: {req.get('parent_name') or 'User'}\n"
                f"Phone: {owner_phone}\n"
                f"Class: {req.get('class_name') or 'N/A'}\n"
                f"Subjects: {req.get('subjects') or 'N/A'}\n"
                f"Students: {req.get('student_count') or 1}\n"
                f"Budget: {req.get('budget') or 'Discuss'}\n"
                f"Address: {req.get('address') or 'N/A'}\n"
                f"Area: {req.get('area') or 'N/A'}\n"
                f"Locality: {req.get('apartment') or 'N/A'}\n"
                f"Notes: {req.get('notes') or 'N/A'}"
            )
            if remaining is not None:
                details += f"\n\nRemaining group asks: {remaining}"
            return details

        profile_table = "tutor_profiles" if role == "tutor" else "student_profiles"
        tutor = db.query(f"SELECT name, phone, area FROM {profile_table} WHERE email=?", (self.user_email,), True)
        tutor_name = tutor.get("name") if tutor else ("Tutor" if role == "tutor" else "Student")
        tutor_phone = tutor.get("phone") if tutor else ""
        tutor_area = tutor.get("area") if tutor else ""
        request_key = self.group_request_key(
            req.get("parent_email"),
            req.get("apartment"),
            req.get("class_name"),
            req.get("subjects")
        )

        existing = db.query(
            "SELECT id FROM group_tuition_interest WHERE request_key=? AND tutor_email=?",
            (request_key, self.user_email),
            True
        )
        if existing:
            show_popup(
                "Group Request Details",
                group_request_detail_text()
            )
            return

        interest_data = {
            "request_key": request_key,
            "parent_email": req.get("parent_email") or "",
            "parent_phone": owner_phone,
            "owner_role": requester_role,
            "tutor_email": self.user_email,
            "tutor_name": tutor_name,
            "tutor_phone": tutor_phone,
            "tutor_area": tutor_area,
            "actor_role": role,
            "message": "Interested in this group request",
            "parent_name": req.get("parent_name") or "",
            "request_area": req.get("area") or "",
            "request_class": req.get("class_name") or "",
            "request_subjects": req.get("subjects") or "",
            "request_apartment": req.get("apartment") or "",
            "status": "interested"
        }
        db.query(
            "INSERT INTO group_tuition_interest (request_key, parent_email, tutor_email, tutor_name, tutor_phone, tutor_area, message, status) VALUES (?,?,?,?,?,?,?,?)",
            (
                request_key,
                interest_data["parent_email"],
                self.user_email,
                tutor_name,
                tutor_phone,
                tutor_area,
                interest_data["message"],
                "interested"
            )
        )
        new_balance = group_balance - 1
        db.query("UPDATE users SET group_request_credits=? WHERE email=?", (new_balance, self.user_email))
        db.save_to_cloud("users", self.user_email, {"group_request_credits": new_balance, "role": role})
        cloud_key = f"{request_key}_{self.user_email.replace('.', '_').replace('@', '_')}"
        cloud_ok = db.save_to_cloud("group_tuition_interest", cloud_key, interest_data)
        show_popup(
            "Group Request Details",
            group_request_detail_text(new_balance) if cloud_ok else "Saved locally. Cloud sync failed, check internet."
        )

    def sync_group_interest_from_cloud(self):
        cloud_interest = db.get_all_from_cloud("group_tuition_interest")
        if not isinstance(cloud_interest, dict):
            return []

        synced = []
        for _key, item in cloud_interest.items():
            if not isinstance(item, dict) or item.get("parent_email") != self.user_email:
                continue
            synced.append(item)
            existing = db.query(
                "SELECT id FROM group_tuition_interest WHERE request_key=? AND tutor_email=?",
                (item.get("request_key") or "", item.get("tutor_email") or ""),
                True
            )
            params = (
                item.get("request_key") or "",
                self.user_email,
                item.get("tutor_email") or "",
                item.get("tutor_name") or "Tutor",
                item.get("tutor_phone") or "",
                item.get("tutor_area") or "",
                item.get("message") or "",
                item.get("status") or "interested"
            )
            if existing:
                db.query(
                    "UPDATE group_tuition_interest SET tutor_name=?, tutor_phone=?, tutor_area=?, message=?, status=? WHERE id=?",
                    (params[3], params[4], params[5], params[6], params[7], existing.get("id"))
                )
            else:
                db.query(
                    "INSERT INTO group_tuition_interest (request_key, parent_email, tutor_email, tutor_name, tutor_phone, tutor_area, message, status) VALUES (?,?,?,?,?,?,?,?)",
                    params
                )
        return synced

    def show_interested_tutors(self):
        cloud_items = self.sync_group_interest_from_cloud()
        c = BoxLayout(orientation='vertical', padding=15, spacing=10)
        set_rounded_panel(c)
        gl = GridLayout(cols=1, spacing=10, size_hint_y=None)
        gl.bind(minimum_height=gl.setter('height'))

        interests = cloud_items or db.query(
            "SELECT * FROM group_tuition_interest WHERE parent_email=? ORDER BY created_at DESC",
            (self.user_email,)
        )
        if interests:
            for item in interests:
                row = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(125), padding=8, spacing=4)
                set_rounded_panel(row, (0.9, 0.95, 1, 1))
                row.add_widget(Label(
                    text=(
                        f"[b]{item.get('tutor_name') or 'Tutor'}[/b]\n"
                        f"Phone: {item.get('tutor_phone') or 'N/A'} | Area: {item.get('tutor_area') or 'N/A'}\n"
                        f"Message: {item.get('message') or 'Interested'}"
                    ),
                    markup=True,
                    color=(0, 0, 0, 1),
                    halign='left',
                    valign='middle',
                    text_size=(Window.width - dp(90), None)
                ))
                gl.add_widget(row)
        else:
            gl.add_widget(Label(text="No tutors interested yet.", color=MUTED, size_hint_y=None, height=dp(60)))

        sc = ScrollView()
        sc.add_widget(gl)
        c.add_widget(sc)
        close = themed_button("CLOSE", DANGER, 45)
        popup = Popup(title="Interested Tutors", content=c, size_hint=(0.92, 0.85))
        close.bind(on_press=popup.dismiss)
        c.add_widget(close)
        popup.open()


# ==========================================
# 2. CHILD PORTALS
# ==========================================

class StudentPortal(BasePortal):
    c_lbl = ObjectProperty(None)
    name_lbl = ObjectProperty(None)

    def __init__(self, **kwargs):
        # 1. Initialize labels BEFORE super() so the .kv file can find them immediately
        self.name_lbl = Label(text="Welcome")
        self.c_lbl = Label(text="0")

        # 2. Now call super(), which triggers the .kv file loading
        super().__init__(**kwargs)

        # 3. Main Layout Setup
        self.l = BoxLayout(orientation='vertical', padding=10, spacing=10)
        set_rounded_panel(self.l, BG, 0)

        # 4. Header Card (Profile/Credits Area)
        h_card = FloatLayout(size_hint_y=None, height=dp(82))
        set_rounded_panel(h_card)
        logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "watermark_logo.png")

        # 5. Apply styling to the already created Name Label
        self.name_lbl.color = TEXT
        self.name_lbl.bold = True
        self.name_lbl.font_size = '12sp'
        self.name_lbl.halign = 'left'
        self.name_lbl.valign = 'middle'
        self.name_lbl.size_hint = (0.68, None)
        self.name_lbl.height = dp(34)
        self.name_lbl.pos_hint = {'x': 0.03, 'y': 0.04}
        self.name_lbl.bind(size=lambda i, v: setattr(self.name_lbl, 'text_size', i.size))

        # 6. Apply styling to the already created Credit Label
        self.c_lbl.color = (1, 1, 1, 1)
        self.c_lbl.bold = True
        self.c_lbl.size_hint = (None, None)
        self.c_lbl.size = (dp(40), dp(40))
        self.c_lbl.pos_hint = {'right': 0.97, 'top': 0.95}

        with self.c_lbl.canvas.before:
            Color(*SUCCESS)
            self.c_lbl.bg = RoundedRectangle(
                pos=self.c_lbl.pos,
                size=self.c_lbl.size,
                radius=[20, ]
            )

        # Bind the background to follow the label's position and size
        self.c_lbl.bind(
            pos=lambda i, v: setattr(self.c_lbl.bg, 'pos', i.pos),
            size=lambda i, v: setattr(self.c_lbl.bg, 'size', i.size)
        )

        # 7. Assemble Header Card
        if os.path.exists(logo_path):
            h_card.add_widget(Image(
                source=logo_path,
                size_hint=(None, None),
                size=(dp(42), dp(42)),
                pos_hint={'x': 0.04, 'top': 0.93},
                allow_stretch=True,
                keep_ratio=True
            ))
        h_card.add_widget(self.name_lbl)
        h_card.add_widget(Label(
            text="Credits:",
            color=MUTED,
            font_size='11sp',
            size_hint=(None, None),
            size=(dp(52), dp(22)),
            pos_hint={'right': 0.82, 'top': 0.84}
        ))
        h_card.add_widget(self.c_lbl)

        # Logout Button
        lo = themed_button("OUT", DANGER, 35)
        lo.size_hint = (None, None)
        lo.width = dp(85)
        lo.pos_hint = {'right': 0.97, 'y': 0.08}
        lo.bind(on_press=lambda x: setattr(self.manager, 'current', 'login'))
        h_card.add_widget(lo)

        self.l.add_widget(h_card)

        # 8. Action Buttons (Messages/Offers)
        btns = GridLayout(cols=1, size_hint_y=None, height=dp(220), spacing=5)
        m_b = themed_button("MESSAGES", PRIMARY, 50)
        o_b = themed_button("OFFERS", PURPLE, 50)
        g_b = themed_button("POST GROUP", SUCCESS, 50)
        gr_b = themed_button("GROUP REQUESTS", (0.35, 0.45, 0.85, 1), 50)

        m_b.bind(on_press=lambda x: self.show_messages())
        o_b.bind(on_press=lambda x: self.show_offers("student"))
        g_b.bind(on_press=lambda x: self.show_group_tuition_form())
        gr_b.bind(on_press=lambda x: self.show_group_requests())

        btns.add_widget(m_b)
        btns.add_widget(o_b)
        btns.add_widget(g_b)
        btns.add_widget(gr_b)
        self.l.add_widget(btns)

        # 9. Search and Content Area
        self.srch = themed_input("Search Area")
        self.srch.bind(text=lambda i, v: self.load(v.lower()))
        self.l.add_widget(self.srch)

        # Scrollable Grid for dynamic content
        self.gl = GridLayout(cols=1, spacing=12, size_hint_y=None)
        self.gl.bind(minimum_height=self.gl.setter('height'))

        s = ScrollView()
        s.add_widget(self.gl)
        self.l.add_widget(s)

        # Add the main vertical box to the Screen
        self.add_widget(self.l)

    import threading  # Make sure this is at the very top of your main.py

    def on_enter(self):
        # --- 1. SET UP THE UI IMMEDIATELY ---
        # Log for debugging (Check your Pycharm console)
        print(f"DEBUG: Entering portal for email: {self.user_email}")

        # Initialize a default name
        display_name = "STUDENT"

        try:
            # Fetch the name from the local database
            r = db.query("SELECT name FROM student_profiles WHERE email=?", (self.user_email,), True)

            # Log the result to see what the DB is actually returning
            print(f"DEBUG: Database query result: {r}")

            # Handle different return types (List of dicts vs single dict)
            if r:
                data = r[0] if isinstance(r, list) else r
                # .get('name') returns None if key is missing;
                # 'or' ensures we use "STUDENT" if name is None or empty string
                display_name = data.get('name') or "STUDENT"

        except Exception as e:
            print(f"DEBUG: Database error in on_enter: {e}")
            display_name = "STUDENT"

        # Update the label safely
        if hasattr(self, 'name_lbl') and self.name_lbl is not None:
            # We call .upper() only after ensuring display_name is a valid string
            self.name_lbl.text = f"Welcome, [b]{str(display_name).upper()}[/b]"
            self.name_lbl.markup = True
        else:
            print("DEBUG: Warning - 'name_lbl' not found on this screen.")

        # --- 2. LOAD LOCAL DATA ---
        # Show whatever is already in the phone's database (lists, stats, etc.)
        try:
            self.load()
        except Exception as e:
            print(f"DEBUG: Error during self.load(): {e}")

        # --- 3. SYNC WITH CLOUD IN THE BACKGROUND ---
        # This prevents the UI from freezing while waiting for a slow network
        import threading
        threading.Thread(target=self.sync_with_cloud, daemon=True).start()

        # --- 4. UPDATE CREDITS ---
        if hasattr(self, 'update_credits'):
            try:
                self.update_credits()
            except Exception as e:
                print(f"DEBUG: Error updating credits: {e}")

    def sync_with_cloud(self):
        try:
            firebase_tutors = db.get_all_from_cloud("tutor_profiles")
            if isinstance(firebase_tutors, dict):
                for _key, tutor in firebase_tutors.items():
                    if isinstance(tutor, dict) and tutor.get("status") == "approved":
                        sync_tutor_profile_to_local(tutor)

            response = requests.get(CLOUD_URL, params={"action": "get_tutors"}, timeout=15)

            # Check if Google actually sent a successful 200 response
            if response.status_code != 200:
                print(f"Cloud Sync failed: Server returned status {response.status_code}")
                return

            data = response.json()
            # ... rest of your list check logic ...

            # Check if data is actually a list before looping
            if isinstance(data, list):
                for t in data:
                    t["status"] = "approved"
                    sync_tutor_profile_to_local(t)
                from kivy.clock import Clock
                Clock.schedule_once(lambda dt: self.load())
            else:
                print(f"Sync Notice: Expected list but got {type(data)}. Content: {data}")

        except Exception as e:
            print(f"Cloud Sync failed: {e}")

    def load(self, q=""):
        self.gl.clear_widgets()
        try:
            firebase_tutors = db.get_all_from_cloud("tutor_profiles")
            if isinstance(firebase_tutors, dict):
                for _key, tutor in firebase_tutors.items():
                    if isinstance(tutor, dict) and tutor.get("status") == "approved":
                        sync_tutor_profile_to_local(tutor)

            # Pass the action parameter to trigger the correct 'if' block in Google Script
            response = requests.get(CLOUD_URL, params={"action": "get_tutors"}, timeout=15)

            if response.status_code == 200 and response.text.strip():  # Added text check
                try:
                    tutors = response.json()

                    if isinstance(tutors, list):
                        for t in tutors:
                            t["status"] = "approved"
                            sync_tutor_profile_to_local(t)
                    else:
                        # This captures the {"status":"active"...} message
                        print(f"Sync Notice: Script returned a message instead of data: {tutors}")
                except Exception as json_err:
                    print(f"JSON Parsing Error: {json_err}. Raw text: {response.text}")
            else:
                print(f"Cloud Sync failed: Server returned status {response.status_code} or empty body.")

        except Exception as e:
            print(f"Connection failed: {e}")

        # --- DISPLAY LOGIC (Your existing code below works fine) ---
        # ...

        # ... rest of your display logic follows ...

        # --- DISPLAY LOGIC ---
        sql = "SELECT * FROM tutor_profiles WHERE status='approved'"
        p = ()
        if q:
            sql += " AND (LOWER(area) LIKE ? OR LOWER(city) LIKE ? OR LOWER(tuition_mode) LIKE ?)"
            p = (f"%{q.lower()}%", f"%{q.lower()}%", f"%{q.lower()}%")

        font_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "material-icons.ttf")

        try:
            tutors = db.query(sql, p)
            if not tutors:
                self.gl.add_widget(Label(text="No approved tutors found.", color=MUTED, size_hint_y=None, height=dp(50)))
                return

            for s in tutors:
                c = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(180), padding=dp(15), spacing=5)
                set_rounded_panel(c)

                subject_data = s.get('subjects') or "Subjects not listed"
                t_mode = s.get('tuition_mode') or "Not specified"

                mode_icon = "[Online]" if "online" in str(t_mode).lower() else "[Home]"

                label_args = {
                    "text": (
                        f"[color=1A73E8][b]TUTOR: {str(s.get('name') or 'User').upper()}[/b][/color]\n"
                        f"Subjects: {subject_data}\n"
                        f"{mode_icon} Mode: {t_mode}\n"
                        f"Area: {s.get('area') or 'N/A'}, {s.get('city') or 'N/A'}"
                    ),
                    "markup": True,
                    "color": (0, 0, 0, 1),
                    "halign": 'left',
                    "valign": 'middle',
                    "text_size": (Window.width - dp(80), None)
                }

                if os.path.exists(font_path):
                    label_args["font_name"] = font_path

                c.add_widget(Label(**label_args))

                b = themed_button("UNLOCK", SUCCESS, 45)
                b.bind(on_press=lambda x, d=s: self.handle_req(d))
                c.add_widget(b)
                self.gl.add_widget(c)
        except Exception as e:
            print(f"StudentPortal display failed: {e}")
            self.gl.add_widget(Label(text="Could not load tutors. Please try again.", color=DANGER, size_hint_y=None, height=dp(60)))


class TutorPortal(BasePortal):
    # Ensure these properties are declared at the class level
    c_lbl = ObjectProperty(None)
    name_lbl = ObjectProperty(None)

    def __init__(self, **kwargs):
        # 1. Initialize labels BEFORE super() so the .kv file can find them
        self.name_lbl = Label(text="Welcome")
        self.c_lbl = Label(text="0")

        # 2. Call super() to load the .kv rules
        super().__init__(**kwargs)

        # 3. Main Layout Setup
        self.l = BoxLayout(orientation='vertical', padding=10, spacing=10)
        set_rounded_panel(self.l, BG, 0)

        # 4. Header Card Setup
        h_card = FloatLayout(size_hint_y=None, height=dp(82))
        set_rounded_panel(h_card)
        logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "watermark_logo.png")

        # 5. Apply styling to the Name Label
        self.name_lbl.color = TEXT
        self.name_lbl.bold = True
        self.name_lbl.font_size = '12sp'
        self.name_lbl.halign = 'left'
        self.name_lbl.valign = 'middle'
        self.name_lbl.size_hint = (0.68, None)
        self.name_lbl.height = dp(34)
        self.name_lbl.pos_hint = {'x': 0.03, 'y': 0.04}
        self.name_lbl.bind(size=lambda i, v: setattr(self.name_lbl, 'text_size', i.size))

        # 6. Apply styling to the Credit Label
        self.c_lbl.color = (1, 1, 1, 1)
        self.c_lbl.bold = True
        self.c_lbl.size_hint = (None, None)
        self.c_lbl.size = (dp(40), dp(40))
        self.c_lbl.pos_hint = {'right': 0.97, 'top': 0.95}

        with self.c_lbl.canvas.before:
            Color(*SUCCESS)
            self.c_lbl.bg = RoundedRectangle(
                pos=self.c_lbl.pos,
                size=self.c_lbl.size,
                radius=[20, ]
            )

        self.c_lbl.bind(
            pos=lambda i, v: setattr(self.c_lbl.bg, 'pos', i.pos),
            size=lambda i, v: setattr(self.c_lbl.bg, 'size', i.size)
        )

        # 7. Assemble Header Card
        if os.path.exists(logo_path):
            h_card.add_widget(Image(
                source=logo_path,
                size_hint=(None, None),
                size=(dp(42), dp(42)),
                pos_hint={'x': 0.04, 'top': 0.93},
                allow_stretch=True,
                keep_ratio=True
            ))
        h_card.add_widget(self.name_lbl)
        h_card.add_widget(Label(
            text="Credits:",
            color=MUTED,
            font_size='11sp',
            size_hint=(None, None),
            size=(dp(52), dp(22)),
            pos_hint={'right': 0.82, 'top': 0.84}
        ))
        h_card.add_widget(self.c_lbl)

        # Logout Button
        lo = themed_button("OUT", DANGER, 35)
        lo.size_hint = (None, None)
        lo.width = dp(85)
        lo.pos_hint = {'right': 0.97, 'y': 0.08}
        lo.bind(on_press=lambda x: setattr(self.manager, 'current', 'login'))
        h_card.add_widget(lo)

        self.l.add_widget(h_card)

        # 8. Action Buttons (Tutor specific: connects to "tutor" offers)
        btns = GridLayout(cols=1, size_hint_y=None, height=dp(220), spacing=5)
        m_b = themed_button("MESSAGES", PRIMARY, 50)
        o_b = themed_button("OFFERS", PURPLE, 50)
        post_b = themed_button("POST GROUP", (0.2, 0.55, 0.75, 1), 50)
        g_b = themed_button("GROUP REQUESTS", SUCCESS, 50)

        m_b.bind(on_press=lambda x: self.show_messages())
        o_b.bind(on_press=lambda x: self.show_offers("tutor"))
        post_b.bind(on_press=lambda x: self.show_group_tuition_form())
        g_b.bind(on_press=lambda x: self.show_group_requests())

        btns.add_widget(m_b)
        btns.add_widget(o_b)
        btns.add_widget(post_b)
        btns.add_widget(g_b)
        self.l.add_widget(btns)

        # 9. Search and Content Area
        self.srch = themed_input("Search Area")
        self.srch.bind(text=lambda i, v: self.load(v.lower()))
        self.l.add_widget(self.srch)

        # Scrollable Grid for dynamic student content
        self.gl = GridLayout(cols=1, spacing=12, size_hint_y=None)
        self.gl.bind(minimum_height=self.gl.setter('height'))

        s = ScrollView()
        s.add_widget(self.gl)
        self.l.add_widget(s)

        # Add the main vertical box to the Screen
        self.add_widget(self.l)

    import threading
    from kivy.clock import Clock

    def on_enter(self):
        # 1. UI Setup (Welcome Name)
        r = db.query("SELECT name FROM tutor_profiles WHERE email=?", (self.user_email,), True)
        display_name = r['name'] if (r and r['name']) else "GUEST"
        self.name_lbl.text = f"Welcome, [b]{display_name.upper()}[/b]"
        self.name_lbl.markup = True

        # 2. Start Cloud Sync in the BACKGROUND (Doesn't freeze UI)
        threading.Thread(target=self.cloud_sync_students, daemon=True).start()

        # 3. Load local data immediately
        self.update_credits()
        self.load()

    def cloud_sync_students(self):
        try:
            firebase_students = db.get_all_from_cloud("student_profiles")
            if isinstance(firebase_students, dict):
                for _key, student in firebase_students.items():
                    if isinstance(student, dict) and student.get("status") == "approved":
                        sync_student_profile_to_local(student)

            # 1. Ensure CLOUD_URL is accessible
            response = requests.get(CLOUD_URL, params={"action": "get_approved_students"}, timeout=15)

            # 2. Check if Google sent back an error page instead of data
            if "text/html" in response.headers.get("Content-Type", ""):
                print("Sync Error: Google Script returned an error page. Check your Sheet tab name!")
                return

            data = response.json()

            if isinstance(data, list):
                for s in data:
                    s["status"] = "approved"
                    sync_student_profile_to_local(s)

                from kivy.clock import Clock
                # Ensure the load() function exists in this class
                Clock.schedule_once(lambda dt: self.load())
            else:
                print(f"Notice: Expected list, got {type(data)}")

        except Exception as e:
            print(f"Background Sync failed: {e}")

    def load(self, q=""):
        self.gl.clear_widgets()

        # --- CLOUD SYNC: Pull latest approved students ---
        try:
            firebase_students = db.get_all_from_cloud("student_profiles")
            if isinstance(firebase_students, dict):
                for _key, student in firebase_students.items():
                    if isinstance(student, dict) and student.get("status") == "approved":
                        sync_student_profile_to_local(student)

            # We request 'get_approved_students' for the Tutor Portal
            response = requests.get(CLOUD_URL, params={"action": "get_approved_students"}, timeout=15)

            if response.status_code == 200 and response.text.strip():
                data = response.json()
                if isinstance(data, list):
                    for s in data:
                        # Update local database with cloud data
                        s["status"] = "approved"
                        sync_student_profile_to_local(s)
                else:
                    print(f"Background Sync Notice: {data}")
        except Exception as e:
            print(f"Background Sync failed: {e}")

        # --- DISPLAY LOGIC: Show from local SQL database ---
        sql = "SELECT * FROM student_profiles WHERE status='approved'"
        p = ()

        if q:
            q_lower = q.lower()
            sql += " AND (LOWER(area) LIKE ? OR LOWER(city) LIKE ?)"
            p = (f"%{q_lower}%", f"%{q_lower}%")

        for s in db.query(sql, p):
            c = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(160), padding=dp(15), spacing=5)
            set_rounded_panel(c)

            s_name = str(s.get('name') or "Unknown Student").upper()
            s_class = s.get('class') or "N/A"
            s_area = s.get('area') or "Not Specified"

            lbl_text = (
                f"[color=1A73E8][b]STUDENT: {s_name}[/b][/color]\n"
                f"Class: {s_class}\n"
                f"Area: {s_area}"
            )

            c.add_widget(
                Label(text=lbl_text, markup=True, color=(0, 0, 0, 1), halign='left',
                      text_size=(Window.width - dp(80), None))
            )

            b = themed_button("GET CONTACT", (0.1, 0.7, 0.3, 1), 45)  # Green success button
            b.bind(on_press=lambda x, d=s: self.handle_req(d))
            c.add_widget(b)

            self.gl.add_widget(c)

# ==========================================
# 3. FORMS & LOGIN
# ==========================================

from kivy.properties import ObjectProperty, StringProperty


class StudentForm(BasePortal):
    # Declare properties at the top for logic outside __init__
    c_lbl = ObjectProperty(None)
    name_lbl = ObjectProperty(None)

    def __init__(self, **kwargs):
        # 1. Initialize variables and UI elements
        self.name_lbl = Label(text="Welcome")
        self.c_lbl = Label(text="0")
        self.aadhar_path = None  # Critical to prevent save errors

        super().__init__(**kwargs)

        # Main Layout
        root = BoxLayout(orientation='vertical', padding=10, spacing=10)
        set_rounded_panel(root, BG, 0)

        root.add_widget(Label(
            text="STUDENT REGISTRATION",
            font_size='22sp',
            bold=True,
            color=PRIMARY,
            size_hint_y=None,
            height=dp(60)
        ))

        # Scrollable Form Area
        scroll = ScrollView(size_hint=(1, 1))
        grid = GridLayout(cols=1, spacing=8, size_hint_y=None, padding=10)
        grid.bind(minimum_height=grid.setter('height'))

        # Input Fields
        self.name_in = themed_input("Full Name")
        self.phone_in = themed_input("Phone")
        self.hno_in = themed_input("House No")
        self.strt_in = themed_input("Street")
        self.land_in = themed_input("Landmark")
        self.area_in = themed_input("Area")
        self.city_in = themed_input("City")
        self.pin_in = themed_input("Pin")
        self.cls_in = themed_input("Class")
        self.sub_in = themed_input("Subjects")

        # Upload & Submit UI
        self.doc_lbl = Label(text="No ID Uploaded", color=MUTED, size_hint_y=None, height=dp(25))
        u_btn = themed_button("Upload ID", PRIMARY, 45)
        u_btn.bind(on_press=self.trigger_picker)

        s_btn = themed_button("SUBMIT", SUCCESS, 55)
        s_btn.bind(on_press=self.save)

        # Add all to grid
        fields = [
            self.name_in, self.phone_in, self.hno_in, self.strt_in,
            self.land_in, self.area_in, self.city_in, self.pin_in,
            self.cls_in, self.sub_in, self.doc_lbl, u_btn, s_btn
        ]
        for w in fields:
            grid.add_widget(w)

        scroll.add_widget(grid)
        root.add_widget(scroll)
        self.add_widget(root)

    # --- ANDROID INTENT LOGIC ---
    def trigger_picker(self, _instance):
        if platform == 'android':
            try:
                from jnius import autoclass
                from android import activity
                Intent = autoclass('android.content.Intent')
                intent = Intent(Intent.ACTION_GET_CONTENT)
                intent.setType("*/*")
                intent.addCategory(Intent.CATEGORY_OPENABLE)
                activity.bind(on_activity_result=self.on_file_result)
                autoclass('org.kivy.android.PythonActivity').mActivity.startActivityForResult(intent, 1001)
            except Exception as e:
                show_popup("Error", str(e))
        else:
            # PC Fallback using Kivy's built-in FileChooser
            from kivy.uix.filechooser import FileChooserIconView
            from kivy.uix.popup import Popup
            content = BoxLayout(orientation='vertical', padding=10)
            fc = FileChooserIconView(path=os.path.expanduser("~"), filters=['*.jpg', '*.pdf', '*.png'])
            btn = themed_button("SELECT FILE", SUCCESS)
            content.add_widget(fc)
            content.add_widget(btn)
            p = Popup(title="Choose File", content=content, size_hint=(0.9, 0.9))
            btn.bind(on_press=lambda x: [self.handle_pc_file(fc.selection), p.dismiss()])
            p.open()

    def on_file_result(self, req, res, intent):
        if req != 1001 or not intent:
            return
        try:
            from jnius import autoclass
            uri = intent.getData()
            dest_dir = os.path.join(App.get_running_app().user_data_dir, "uploads")
            if not os.path.exists(dest_dir):
                os.makedirs(dest_dir)

            # Smart extension detection
            ext = ".pdf" if "pdf" in str(uri).lower() else ".png"
            path = os.path.join(dest_dir, f"id_{random.randint(100, 999)}{ext}")

            # Stream the data from the Android Content Resolver
            PythonActivity = autoclass('org.kivy.android.PythonActivity')
            stream = PythonActivity.mActivity.getContentResolver().openInputStream(uri)
            with open(path, 'wb') as f:
                buf = bytearray(1024 * 1024)
                while True:
                    read = stream.read(buf)
                    if read <= 0: break
                    f.write(buf[:read])
            stream.close()

            self.aadhar_path = path
            self.doc_lbl.text = "✓ ID Loaded"
            self.doc_lbl.color = SUCCESS
        except Exception as e:
            show_popup("Error", f"Could not load file: {str(e)}")

    def handle_pc_file(self, sel):
        if sel:
            import shutil
            dest = os.path.join(os.getcwd(), "uploads")
            if not os.path.exists(dest):
                os.makedirs(dest)
            path = os.path.join(dest, os.path.basename(sel[0]))
            shutil.copy2(sel[0], path)
            self.aadhar_path = path
            self.doc_lbl.text = "✓ ID Loaded"
            self.doc_lbl.color = SUCCESS

    # --- SAVE LOGIC ---
    def save(self, *args):
        if not all([self.name_in.text, self.phone_in.text, self.aadhar_path]):
            show_popup("Error", "Please fill all fields and upload ID")
            return

        student_data = {
            "email": self.user_email,
            "name": self.name_in.text,
            "phone": self.phone_in.text,
            "area": self.area_in.text,
            "city": self.city_in.text,
            "landmark": self.land_in.text,
            "house_no": self.hno_in.text,
            "street": self.strt_in.text,
            "pincode": self.pin_in.text,
            "class": self.cls_in.text,
            "subjects": self.sub_in.text,
            "aadhar_path": self.aadhar_path,
            "status": "pending"
        }
        student_data.update(build_id_payload(self.aadhar_path))

        # Local SQLite Save
        db.query(
            "INSERT INTO student_profiles (email, name, phone, area, city, landmark, house_no, street, pincode, class, subjects, aadhar_path, status) VALUES (?,?,?,?,?,?,?,?,?,?,?,?, 'pending')",
            (self.user_email, self.name_in.text, self.phone_in.text, self.area_in.text, self.city_in.text,
             self.land_in.text, self.hno_in.text, self.strt_in.text, self.pin_in.text, self.cls_in.text,
             self.sub_in.text, self.aadhar_path))

        # Cloud Firebase Save
        cloud_success = db.save_to_cloud("student_profiles", self.user_email, student_data)

        if cloud_success:
            show_popup("Done", "Wait for Admin Approval")
            self.manager.current = 'login'
        else:
            show_popup("Sync Issue", "Saved locally, but could not reach cloud. Check internet.")


class TutorForm(BaseForm):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        root = BoxLayout(orientation='vertical', padding=10, spacing=10);
        set_rounded_panel(root, BG, 0)
        root.add_widget(Label(text="TUTOR REGISTRATION", font_size='22sp', bold=True, color=PRIMARY, size_hint_y=None,
                              height=dp(60)))
        scroll = ScrollView(size_hint=(1, 1))
        grid = GridLayout(cols=1, spacing=8, size_hint_y=None, padding=10);
        grid.bind(minimum_height=grid.setter('height'))
        self.name_in = themed_input("Full Name");
        self.phone_in = themed_input("Phone")
        self.hno_in = themed_input("House No");
        self.strt_in = themed_input("Street")
        self.land_in = themed_input("Landmark");
        self.area_in = themed_input("Area")
        self.city_in = themed_input("City");
        self.pin_in = themed_input("Pin")
        self.sub_in = themed_input("Subjects");
        self.qual_in = themed_input("Qualification")
        self.exp_in = themed_input("Experience");
        self.mode_in = themed_input("Tuition Mode")
        self.doc_lbl = Label(text="No ID Uploaded", color=MUTED, size_hint_y=None, height=25)
        u_btn = themed_button("Upload ID", PRIMARY, 45);
        u_btn.bind(on_press=self.trigger_picker)
        s_btn = themed_button("SUBMIT", SUCCESS, 55);
        s_btn.bind(on_press=self.save)
        for w in [self.name_in, self.phone_in, self.hno_in, self.strt_in, self.land_in, self.area_in, self.city_in,
                  self.pin_in, self.sub_in, self.qual_in, self.exp_in, self.mode_in, self.doc_lbl, u_btn,
                  s_btn]: grid.add_widget(w)
        scroll.add_widget(grid);
        root.add_widget(scroll);
        self.add_widget(root)

    def save(self, *args):
        # 1. Validation check
        if not all([self.name_in.text, self.phone_in.text, self.aadhar_path]):
            show_popup("Error", "Please fill all fields and upload ID")
            return

        # 2. Prepare the data dictionary for the Cloud
        # This matches the structure your Admin Dashboard expects to read
        tutor_data = {
            "email": self.user_email,
            "name": self.name_in.text,
            "phone": self.phone_in.text,
            "area": self.area_in.text,
            "city": self.city_in.text,
            "landmark": self.land_in.text,
            "house_no": self.hno_in.text,
            "street": self.strt_in.text,
            "pincode": self.pin_in.text,
            "subjects": self.sub_in.text,
            "qualification": self.qual_in.text,
            "experience": self.exp_in.text,
            "tuition_mode": self.mode_in.text,
            "aadhar_path": self.aadhar_path,
            "status": "pending"  # Crucial: This marks it for the Admin's "pending" list
        }
        tutor_data.update(build_id_payload(self.aadhar_path))

        # 3. Save to LOCAL Database (Your existing code)
        db.query(
            "INSERT INTO tutor_profiles (email, name, phone, area, city, landmark, house_no, street, pincode, subjects, qualification, experience, tuition_mode, aadhar_path, status) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?, 'pending')",
            (self.user_email, self.name_in.text, self.phone_in.text, self.area_in.text, self.city_in.text,
             self.land_in.text, self.hno_in.text, self.strt_in.text, self.pin_in.text, self.sub_in.text,
             self.qual_in.text, self.exp_in.text, self.mode_in.text, self.aadhar_path))

        # 4. Save to CLOUD Database (The new critical step!)
        # This pushes the data to the Firebase URL so other phones can see it
        cloud_success = db.save_to_cloud("tutor_profiles", self.user_email, tutor_data)

        if cloud_success:
            show_popup("Done", "Wait for Admin Approval")
            self.manager.current = 'login'
        else:
            show_popup("Network Error", "Saved locally, but could not sync to cloud. Check internet.")


class Login(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        scroll = ScrollView(do_scroll_x=False)
        anchor = AnchorLayout(anchor_x='center', anchor_y='top', size_hint_y=None, height=dp(390))

        # Main Layout
        l = BoxLayout(
            orientation='vertical',
            padding=[dp(36), dp(34), dp(36), dp(18)],
            spacing=dp(12),
            size_hint=(1, None),
            height=dp(390)
        )
        set_rounded_panel(l, BG, 0)

        # Header
        l.add_widget(Label(
            text="MYGURU LOGIN",
            font_size='24sp',
            bold=True,
            color=PRIMARY,
            size_hint_y=None,
            height=dp(46)
        ))

        # Inputs
        self.e_in = themed_input("Email")
        self.p_in = themed_input("Password", pwd=True)
        l.add_widget(self.e_in)
        l.add_widget(self.p_in)

        # Login Button
        btn = themed_button("LOGIN", PRIMARY, 52)
        btn.bind(on_press=self.do_login)
        l.add_widget(btn)

        reset_btn = Button(
            text="Forgot Password?",
            color=MUTED,
            background_color=(0, 0, 0, 0),
            size_hint_y=None,
            height=dp(34),
            font_size='14sp',
            underline=True
        )
        reset_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'reset_password'))
        l.add_widget(reset_btn)

        # Sign Up Link
        s = Button(
            text="Sign Up",
            color=PRIMARY,
            background_color=(0, 0, 0, 0),
            size_hint_y=None,
            height=dp(36),
            font_size='15sp',
            underline=True
        )
        s.bind(on_press=lambda x: setattr(self.manager, 'current', 'signup'))
        l.add_widget(s)

        anchor.add_widget(l)
        scroll.add_widget(anchor)
        self.add_widget(scroll)

    def do_login(self, *args):
        email = self.e_in.text.strip().lower()
        password = self.p_in.text

        # --- NEW: CLOUD SYNC STEP ---
        # Try to fetch the latest data from the cloud before checking local DB
        try:
            cloud_user_data = cloud_sync.verify_and_pull(email, password)
            if cloud_user_data:
                # Update local DB with fresh data from cloud
                db.execute("INSERT OR REPLACE INTO users (email, password, role, is_verified) VALUES (?, ?, ?, ?)",
                           (email, password, cloud_user_data['role'], cloud_user_data['is_verified']))
        except Exception as e:
            print(f"Sync failed: {e}")  # Fallback to local login if offline

        # 1. Authenticate user credentials
        u = db.query("SELECT * FROM users WHERE email=? AND password=?", (email, password), True)

        if u:
            role = str(u['role']).lower().strip()  # Force lowercase to avoid 'Student' vs 'student' bugs
            print(f"DEBUG: User found with role: {role}")

            # 2. Admin Check
            if role == 'admin':
                self.manager.current = 'admin_screen'
                return

            # 3. Verification Check
            if not u.get('is_verified', 1):  # Default to 1 if column missing
                self.manager.temp_email = email
                self.manager.current = 'verify_email'
                return

            # 4. Profile Check: Form vs Portal
            table = "tutor_profiles" if role == 'tutor' else "student_profiles"
            p = db.query(f"SELECT email FROM {table} WHERE email=?", (email,), True)

            print(f"DEBUG: Checking {table} for {email}. Result: {p}")

            if not p:
                # User hasn't filled out the profile form yet
                target = f"{role}_form"
                print(f"DEBUG: Redirecting to Form: {target}")
                self.manager.get_screen(target).user_email = email
                self.manager.current = target
            else:
                # User already exists in profiles, go to Dashboard
                target = f"{role}_portal"
                print(f"DEBUG: Redirecting to Portal: {target}")
                self.manager.get_screen(target).user_email = email
                self.manager.current = target
        else:
            show_popup("Error", "Invalid Email or Password")


class ResetPassword(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        scroll = ScrollView(do_scroll_x=False)
        layout = BoxLayout(
            orientation='vertical',
            padding=[dp(28), dp(54), dp(28), dp(24)],
            spacing=dp(12),
            size_hint_y=None
        )
        layout.bind(minimum_height=layout.setter('height'))
        set_rounded_panel(layout, BG, 0)

        layout.add_widget(Label(
            text="RESET PASSWORD",
            font_size='22sp',
            bold=True,
            color=PRIMARY,
            size_hint_y=None,
            height=dp(54)
        ))

        self.email_in = themed_input("Registered Email")
        self.code_in = themed_input("Email Code")
        self.new_pwd_in = themed_input("New Password", pwd=True)
        self.confirm_pwd_in = themed_input("Confirm Password", pwd=True)
        self.msg = Label(text="", color=DANGER, size_hint_y=None, height=dp(30), font_size='13sp')

        send_btn = themed_button("SEND CODE", PRIMARY, 48)
        send_btn.bind(on_press=self.send_reset_code)
        reset_btn = themed_button("RESET PASSWORD", SUCCESS, 52)
        reset_btn.bind(on_press=self.reset_password)
        back_btn = Button(
            text="Back to Login",
            background_color=(0, 0, 0, 0),
            color=PRIMARY,
            size_hint_y=None,
            height=dp(34),
            font_size='15sp',
            underline=True
        )
        back_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'login'))

        layout.add_widget(self.email_in)
        layout.add_widget(send_btn)
        layout.add_widget(self.code_in)
        layout.add_widget(self.new_pwd_in)
        layout.add_widget(self.confirm_pwd_in)
        layout.add_widget(reset_btn)
        layout.add_widget(back_btn)
        layout.add_widget(self.msg)

        scroll.add_widget(layout)
        self.add_widget(scroll)

    def find_user_for_reset(self, email):
        user = db.query("SELECT * FROM users WHERE email=?", (email,), True)
        if user:
            return user

        clean_email = email.replace('.', '_')
        cloud_user = db.get_all_from_cloud("users").get(clean_email, {})
        if isinstance(cloud_user, dict) and cloud_user:
            db.query(
                "INSERT OR REPLACE INTO users (email, password, role, is_verified, verification_code) VALUES (?, ?, ?, ?, ?)",
                (
                    email,
                    cloud_user.get("password") or "",
                    cloud_user.get("role") or "student",
                    int(cloud_user.get("is_verified", 1) or 0),
                    cloud_user.get("verification_code") or ""
                )
            )
            return db.query("SELECT * FROM users WHERE email=?", (email,), True)
        return {}

    def send_reset_code(self, *_args):
        email = self.email_in.text.strip().lower()
        if not email:
            self.msg.text = "Enter registered email"
            return

        user = self.find_user_for_reset(email)
        if not user:
            self.msg.text = "Email not registered"
            return

        code = generate_verification_code()
        db.query("UPDATE users SET verification_code=? WHERE email=?", (code, email))
        db.save_to_cloud("users", email, {"verification_code": code})
        self.msg.text = "Sending code..."

        def after_sent(success):
            self.msg.text = "Code sent to email" if success else "Could not send code"

        send_verification_email_safe(email, code, callback=after_sent)

    def reset_password(self, *_args):
        email = self.email_in.text.strip().lower()
        code = self.code_in.text.strip()
        new_pwd = self.new_pwd_in.text
        confirm_pwd = self.confirm_pwd_in.text

        if not (email and code and new_pwd and confirm_pwd):
            self.msg.text = "Fill all fields"
            return
        if new_pwd != confirm_pwd:
            self.msg.text = "Passwords do not match"
            return
        if len(new_pwd) < 4:
            self.msg.text = "Password is too short"
            return

        user = self.find_user_for_reset(email)
        if not user or str(user.get("verification_code") or "") != code:
            cloud_user = db.get_all_from_cloud("users").get(email.replace('.', '_'), {})
            if not isinstance(cloud_user, dict) or str(cloud_user.get("verification_code") or "") != code:
                self.msg.text = "Invalid email code"
                return

        db.query(
            "UPDATE users SET password=?, verification_code='', is_verified=1 WHERE email=?",
            (new_pwd, email)
        )
        db.save_to_cloud("users", email, {"password": new_pwd, "verification_code": "", "is_verified": 1})
        self.msg.text = ""
        show_popup("Password Updated", "You can now login with your new password.")
        self.manager.current = 'login'


from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.togglebutton import ToggleButton
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.metrics import dp


class Signup(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        scroll = ScrollView(do_scroll_x=False)
        layout = BoxLayout(
            orientation='vertical',
            padding=[dp(28), dp(70), dp(28), dp(24)],
            spacing=dp(14),
            size_hint_y=None
        )
        layout.bind(minimum_height=layout.setter('height'))

        # 1. Background/Watermark Logic
        self._set_watermark(layout)

        # 2. Header
        layout.add_widget(Label(
            text="SIGN UP",
            font_size='24sp',
            bold=True,
            color=PRIMARY if 'PRIMARY' in globals() else (0.2, 0.6, 1, 1),
            size_hint_y=None,
            height=dp(56)
        ))

        # 3. Input Fields
        self.email = themed_input("Email")
        self.pwd = themed_input("Password", pwd=True)

        # 4. Role Selection (Toggle Buttons)
        role_layout = BoxLayout(size_hint_y=None, height=dp(46), spacing=dp(10))
        self.s_btn = ToggleButton(
            text='Student',
            group='role',
            state='down',
            background_normal="",
            background_color=(0.35, 0.35, 0.35, 1),
            color=(1, 1, 1, 1),
            font_size='15sp'
        )
        self.t_btn = ToggleButton(
            text='Tutor',
            group='role',
            background_normal="",
            background_color=PRIMARY,
            color=(1, 1, 1, 1),
            font_size='15sp'
        )
        role_layout.add_widget(self.s_btn)
        role_layout.add_widget(self.t_btn)

        # 5. Buttons
        reg_btn = themed_button("REGISTER", SUCCESS, 56)
        reg_btn.bind(on_press=self.do_signup)

        back_btn = Button(
            text="Back to Login",
            background_color=(0, 0, 0, 0),
            color=PRIMARY if 'PRIMARY' in globals() else (0.2, 0.6, 1, 1),
            size_hint_y=None,
            height=dp(36),
            font_size='15sp',
            underline=True
        )
        back_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'login'))

        # 6. Status Message Label
        self.msg = Label(
            text="",
            color=DANGER if 'DANGER' in globals() else (1, 0, 0, 1),
            size_hint_y=None,
            height=dp(28)
        )

        # Adding widgets to layout in order
        layout.add_widget(self.email)
        layout.add_widget(self.pwd)
        layout.add_widget(role_layout)
        layout.add_widget(reg_btn)
        layout.add_widget(back_btn)
        layout.add_widget(self.msg)

        scroll.add_widget(layout)
        self.add_widget(scroll)

    def _set_watermark(self, layout):
        """Internal helper to prevent NameErrors if external function is missing."""
        try:
            # Try to call the global function if it exists
            if 'set_watermark' in globals():
                set_watermark(layout)
            else:
                # Fallback: Add a simple background color or logo here if needed
                print("Note: 'set_watermark' function not found, skipping background setup.")
        except Exception as e:
            print(f"Watermark error: {e}")

    def do_signup(self, _instance):
        from email_utils import send_verification_email_safe, generate_verification_code

        role = 'student' if self.s_btn.state == 'down' else 'tutor'
        email = self.email.text.strip()
        password = self.pwd.text

        if not (email and password):
            self.msg.text = "Please fill all fields"
            return

        # Database Check
        existing = db.query("SELECT email FROM users WHERE email=?", (email,), fetchone=True)
        if existing:
            self.msg.text = "Email already registered!"
            return

        verification_code = generate_verification_code()

        # Database Insert (Initial)
        ok = db.query(
            "INSERT INTO users (email, password, role, is_verified, verification_code) VALUES (?, ?, ?, 0, ?)",
            (email, password, role, verification_code)
        )

        if ok:
            # Loading UI
            content = BoxLayout(orientation='vertical', padding=20, spacing=10)
            content.add_widget(Label(text="Sending verification email...", color=(1, 1, 1, 1)))
            loading_popup = Popup(title="Please Wait", content=content, size_hint=(0.7, 0.3), auto_dismiss=False)
            loading_popup.open()

            def after_email_sent(success):
                loading_popup.dismiss()
                if success:
                    # --- CLOUD SYNC START ---
                    # This pushes the data to Firebase so the Admin can see it
                    user_data = {
                        "email": email,
                        "role": role,
                        "status": "pending",
                        "is_verified": 0
                    }
                    db.save_to_cloud("users", email, user_data)
                    # --- CLOUD SYNC END ---

                    # Pass data to Manager
                    self.manager.temp_email = email
                    self.manager.temp_role = role
                    self.manager.temp_password = password

                    self.manager.current = 'verify_email'
                    self.msg.text = ""
                else:
                    # Rollback if email fails
                    db.query("DELETE FROM users WHERE email=?", (email,))
                    self.msg.text = "Email failed. Check your connection."
                    self.pwd.text = ""  # Security: clear password

            # Trigger Async Email
            send_verification_email_safe(email, verification_code, after_email_sent)
        else:
            self.msg.text = "Database error. Please try again."


from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen
from email_utils import resend_verification_code_async  #


class VerifyEmail(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Main layout
        l = BoxLayout(orientation='vertical', padding=50, spacing=20)
        set_rounded_panel(l, BG, 0)

        # Header and Input
        l.add_widget(Label(text="Enter Email Code", color=TEXT, font_size='18sp', bold=True))
        self.c_in = themed_input("6-Digit Code")
        l.add_widget(self.c_in)

        # Verify Button
        b_verify = themed_button("VERIFY", SUCCESS, 55)
        b_verify.bind(on_press=self.verify)
        l.add_widget(b_verify)

        # Resend Button (The new addition)
        # Using a secondary color or smaller height to distinguish it from the main action
        self.b_resend = themed_button("RESEND CODE", (0.46, 0.46, 0.46, 1), 45)
        self.b_resend.bind(on_press=self.on_resend_click)
        l.add_widget(self.b_resend)

        self.add_widget(l)

    def verify(self, *args):
        # 1. Get the running app instance correctly
        from kivymd.app import MDApp
        app_instance = MDApp.get_running_app()

        # 2. Retrieve email and code
        e = getattr(self.manager, 'temp_email', '')
        c = self.c_in.text.strip()

        # 3. Use app_instance to reach the db_manager
        user = app_instance.db_manager.query(
            "SELECT * FROM users WHERE email=? AND verification_code=?",
            (e, c),
            fetchone=True
        )

        if user:
            app_instance.db_manager.query("UPDATE users SET is_verified=1 WHERE email=?", (e,))
            show_popup("Account Verified", "You can now login to ManaGuru.")
            self.manager.current = 'login'
        else:
            show_popup("Error", "Invalid code. Please try again.")

    def on_resend_click(self, *args):
        email = getattr(self.manager, 'temp_email', '')
        if not email:
            show_popup("Error", "Email not found. Please sign up again.")
            return

        # Disable button briefly to prevent spamming
        self.b_resend.disabled = True
        self.b_resend.text = "SENDING..."

        # Trigger the background process from email_utils.py
        app_instance = MDApp.get_running_app()
        resend_verification_code_async(
            email,
            app_instance.db_manager,
            callback=self.on_resend_complete
        )

    def on_resend_complete(self, success):
        # Re-enable the button
        self.b_resend.disabled = False
        self.b_resend.text = "RESEND CODE"

        if success:
            show_popup("Sent", "A new 6-digit code has been sent to your email.")
        else:
            show_popup("Failed", "Could not send code. Check your internet connection.")


class AdminDashboard(Screen):
    def infer_credit_request_role(self, email, request_data=None):
        request_data = request_data or {}
        role = str(request_data.get('role') or '').lower()
        if role in ('student', 'tutor'):
            return role

        clean_email = email.replace('.', '_')
        cloud_user = db.get_all_from_cloud("users").get(clean_email, {})
        if isinstance(cloud_user, dict):
            role = str(cloud_user.get('role') or '').lower()
            if role in ('student', 'tutor'):
                return role

        tutor_profile = db.get_all_from_cloud("tutor_profiles").get(clean_email, {})
        if isinstance(tutor_profile, dict) and tutor_profile:
            return "tutor"

        return "student"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.l = BoxLayout(orientation='vertical', padding=dp(8), spacing=dp(8))
        set_rounded_panel(self.l, BG, 0)
        self.l.add_widget(Label(text="ADMIN PANEL", bold=True, color=PRIMARY,
                                size_hint_y=None, height=dp(38), font_size='18sp'))

        self.tp = TabbedPanel(do_default_tab=False)
        self.tp.tab_width = max(dp(68), Window.width / 5)
        self.tp.tab_height = dp(40)

        # --- Tab 1: Manage ---
        self.t1 = TabbedPanelItem(text="Manage")
        self.gl_m = GridLayout(cols=1, spacing=dp(8), size_hint_y=None)
        self.gl_m.bind(minimum_height=self.gl_m.setter('height'))
        c1 = BoxLayout(orientation='vertical', padding=dp(6), spacing=dp(8))
        set_rounded_panel(c1, (1, 1, 1, 1))
        self.sb = themed_input("Search User")
        self.sb.bind(text=lambda i, v: self.load_m(v.lower()))
        c1.add_widget(self.sb)
        s1 = ScrollView()
        s1.add_widget(self.gl_m)
        c1.add_widget(s1)
        self.t1.add_widget(c1)

        # --- Tab 2: Verify ---
        self.t2 = TabbedPanelItem(text="Verify")
        self.g2 = GridLayout(cols=1, spacing=dp(8), size_hint_y=None)
        self.g2.bind(minimum_height=self.g2.setter('height'))
        c2 = BoxLayout(orientation='vertical', padding=dp(6), spacing=dp(8))
        set_rounded_panel(c2, (1, 1, 1, 1))
        s2 = ScrollView()
        s2.add_widget(self.g2)
        c2.add_widget(s2)
        self.t2.add_widget(c2)

        # --- Tab 3: Credits ---
        self.t3 = TabbedPanelItem(text="Credits")
        self.g3 = GridLayout(cols=1, spacing=dp(8), size_hint_y=None)
        self.g3.bind(minimum_height=self.g3.setter('height'))
        c3 = BoxLayout(orientation='vertical', padding=dp(6), spacing=dp(8))
        set_rounded_panel(c3, (1, 1, 1, 1))
        s3 = ScrollView()
        s3.add_widget(self.g3)
        c3.add_widget(s3)
        self.t3.add_widget(c3)

        # --- Tab 4: Offers/Broadcast ---
        self.t4 = TabbedPanelItem(text="Offers")
        c4 = BoxLayout(orientation='vertical', padding=dp(12), spacing=dp(10))
        set_rounded_panel(c4, (0.2, 0.2, 0.2, 1))
        c4.add_widget(Label(text="Broadcast Message", color=(1, 1, 1, 1)))
        self.off_in = TextInput(hint_text="Type message here...", multiline=True)
        c4.add_widget(self.off_in)
        br = BoxLayout(size_hint_y=None, height=50, spacing=10)
        s_b = themed_button("To Students", PRIMARY)
        t_b = themed_button("To Tutors", (0.5, 0.3, 0.8, 1))
        s_b.bind(on_press=lambda x: self.send_b('student'))
        t_b.bind(on_press=lambda x: self.send_b('tutor'))
        br.add_widget(s_b);
        br.add_widget(t_b)
        c4.add_widget(br)
        self.t4.add_widget(c4)

        # --- Tab 5: Group Posts Approval ---
        self.t5 = TabbedPanelItem(text="Group")
        self.g5 = GridLayout(cols=1, spacing=dp(8), size_hint_y=None)
        self.g5.bind(minimum_height=self.g5.setter('height'))
        c5 = BoxLayout(orientation='vertical', padding=dp(6), spacing=dp(8))
        set_rounded_panel(c5, (1, 1, 1, 1))
        refresh_group = themed_button("REFRESH GROUP APPROVAL", PRIMARY, 42)
        refresh_group.bind(on_press=lambda x: self.load_group_posts())
        c5.add_widget(refresh_group)
        s5 = ScrollView()
        s5.add_widget(self.g5)
        c5.add_widget(s5)
        self.t5.add_widget(c5)

        self.tp.add_widget(self.t1);
        self.tp.add_widget(self.t2)
        self.tp.add_widget(self.t3);
        self.tp.add_widget(self.t4)
        self.tp.add_widget(self.t5)
        self.l.add_widget(self.tp)

        # Footer
        footer = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(8))
        ref = themed_button("Refresh All", SUCCESS, 44)
        out = themed_button("Logout", DANGER, 44)
        ref.bind(on_press=lambda x: self.on_enter())
        out.bind(on_press=lambda x: setattr(self.manager, 'current', 'login'))
        footer.add_widget(ref);
        footer.add_widget(out)
        self.l.add_widget(footer)
        self.add_widget(self.l)

    def on_enter(self):
        for loader in (self.load_m, self.load_v, self.load_c, self.load_group_posts):
            try:
                loader()
            except Exception as e:
                print(f"Admin load error in {loader.__name__}: {e}")

        # --- TAB 3: CREDITS LOGIC (Moved outside on_enter) ---

    def group_request_key(self, parent_email, apartment, class_name, subjects=""):
        raw_key = "_".join([str(parent_email or ""), str(apartment or ""), str(class_name or ""), str(subjects or "")])
        for bad_char in [".", "#", "$", "/", "[", "]", "@", " "]:
            raw_key = raw_key.replace(bad_char, "_")
        return raw_key

    def load_group_posts(self):
        self.g5.clear_widgets()
        cloud_requests = db.get_all_from_cloud("group_tuition_requests")
        found = False
        pending_count = 0

        def add_pending_row(key, data):
            row = BoxLayout(
                orientation='vertical',
                size_hint_y=None,
                height=dp(168),
                padding=[dp(12), dp(10), dp(12), dp(10)],
                spacing=dp(8)
            )
            set_rounded_panel(row, SOFT_CARD, 12)
            row.add_widget(Label(
                text=(
                    f"[b]{str(data.get('requester_role') or 'user').upper()} POST[/b]\n"
                    f"{data.get('parent_name') or 'N/A'} | Phone: {data.get('phone') or 'N/A'}\n"
                    f"Area: {data.get('area') or 'N/A'}\n"
                    f"Class: {data.get('class_name') or 'N/A'}\n"
                    f"Locality: {data.get('apartment') or 'N/A'}\n"
                    f"Subjects: {data.get('subjects') or 'N/A'}"
                ),
                markup=True,
                color=TEXT,
                font_size='13sp',
                halign='left',
                valign='top',
                size_hint_y=None,
                height=dp(108),
                text_size=(Window.width - dp(52), None)
            ))
            btn = themed_button("APPROVE POST", SUCCESS, 40)
            btn.bind(on_press=lambda x, k=key, d=data: self.approve_group_post(k, d))
            row.add_widget(btn)
            self.g5.add_widget(row)

        seen_keys = set()
        if isinstance(cloud_requests, dict):
            for key, data in cloud_requests.items():
                if not isinstance(data, dict):
                    continue
                if str(data.get("status") or "").lower() != "pending":
                    continue
                found = True
                pending_count += 1
                seen_keys.add(key)
                add_pending_row(key, data)

        local_pending = db.query("SELECT * FROM group_tuition_requests WHERE LOWER(status)='pending' ORDER BY created_at DESC")
        for data in local_pending:
            key = self.group_request_key(
                data.get("parent_email") or "",
                data.get("apartment") or "",
                data.get("class_name") or "",
                data.get("subjects") or ""
            )
            if key in seen_keys:
                continue
            found = True
            pending_count += 1
            add_pending_row(key, data)

        if not found:
            self.g5.add_widget(Label(text="No pending group posts.", color=MUTED, size_hint_y=None, height=dp(60)))
        else:
            self.g5.add_widget(Label(
                text=f"Pending group posts: {pending_count}",
                color=MUTED,
                size_hint_y=None,
                height=dp(35)
            ))

    def approve_group_post(self, cloud_key, data):
        data = dict(data or {})
        data["status"] = "open"
        db.save_to_cloud("group_tuition_requests", cloud_key, data)

        existing = db.query(
            "SELECT id FROM group_tuition_requests WHERE parent_email=? AND apartment=? AND class_name=?",
            (data.get("parent_email") or "", data.get("apartment") or "", data.get("class_name") or ""),
            True
        )
        if existing:
            db.query("UPDATE group_tuition_requests SET status='open' WHERE id=?", (existing.get("id"),))
        else:
            try:
                count = int(data.get("student_count") or 1)
            except (TypeError, ValueError):
                count = 1
            db.query(
                "INSERT INTO group_tuition_requests (parent_email, parent_name, requester_role, phone, apartment, address, area, class_name, subjects, experience, student_count, budget, notes, status) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (
                    data.get("parent_email") or "",
                    data.get("parent_name") or "User",
                    data.get("requester_role") or "student",
                    data.get("phone") or "",
                    data.get("apartment") or "",
                    data.get("address") or "",
                    data.get("area") or "",
                    data.get("class_name") or "",
                    data.get("subjects") or "",
                    data.get("experience") or "",
                    count,
                    data.get("budget") or "",
                    data.get("notes") or "",
                    "open"
                )
            )
        self.load_group_posts()
        show_popup("Approved", "Group post approved and visible in Group Requests.")

    def load_c(self):
        self.g3.clear_widgets()
        # Fetch all credit purchase requests from Firebase
        cloud_requests = db.get_all_from_cloud("credit_purchases")

        print(f"--- ADMIN DEBUG: Firebase says: {cloud_requests}")

        if not cloud_requests or cloud_requests == "null":
            self.g3.add_widget(Label(text="No pending requests", color=(0, 0, 0, 1)))
            return

        for key, data in cloud_requests.items():
            if not isinstance(data, dict):
                continue

            # 1. Clean status check
            status = str(data.get('status', '')).lower()

            if status == 'pending':
                user_email = data.get('email', 'Unknown')
                utr_val = data.get('utr', 'N/A')
                package_type = data.get('package_type', 'contact_credits')
                amount = data.get('amount', 1000 if package_type == 'group_requests' else 100)

                # 2. Capture the ROLE
                # This is critical to ensure the credits go to the right table
                user_role = self.infer_credit_request_role(user_email, data)

                # 3. UI Row Construction
                row = BoxLayout(size_hint_y=None, height=dp(90), padding=10, spacing=10)
                set_rounded_panel(row, (0.95, 0.95, 0.95, 1))

                # Display info including the role so you can verify visually
                info_text = (
                    f"User: {user_email}\n"
                    f"Role: [b]{user_role.upper()}[/b] | UTR: {utr_val}\n"
                    f"Package: {package_type} | Amount: Rs.{amount}"
                )

                row.add_widget(Label(
                    text=info_text,
                    markup=True,
                    color=(0, 0, 0, 1),
                    font_size='12sp'
                ))

                # 4. Button Binding
                # We now pass the 'user_role' to process_approval
                button_text = "Approve 3 Requests" if package_type == "group_requests" else "Approve 10"
                btn = themed_button(button_text, SUCCESS, 45)
                btn.bind(on_press=lambda x, k=key, e=user_email, r=user_role, p=package_type:
                self.process_approval(k, e, r, p))

                row.add_widget(btn)
                self.g3.add_widget(row)

    def process_approval(self, firebase_key, user_email, role, package_type="contact_credits"):
        # Sanitize email for Firebase path (dots to underscores)
        sanitized_email = user_email.replace('.', '_')

        # Determine the correct profile path based on role
        role = str(role or "student").lower()
        profile_path = "tutor_profiles" if role == "tutor" else "student_profiles"

        try:
            cloud_user = db.get_all_from_cloud("users").get(sanitized_email, {})
            if package_type == "group_requests":
                current_group_requests = 0
                if isinstance(cloud_user, dict) and cloud_user.get("group_request_credits") is not None:
                    try:
                        current_group_requests = int(cloud_user.get("group_request_credits"))
                    except (TypeError, ValueError):
                        current_group_requests = 0

                new_group_requests = current_group_requests + 3
                db.save_to_cloud("credit_purchases", firebase_key, {"status": "approved"})
                db.save_to_cloud("users", sanitized_email, {"group_request_credits": new_group_requests, "role": role})
                updated = db.query(
                    "UPDATE users SET group_request_credits=? WHERE email=?",
                    (new_group_requests, user_email)
                )
                if not updated:
                    db.query(
                        "INSERT INTO users (email, password, role, is_verified, group_request_credits) VALUES (?, '', ?, 1, ?)",
                        (user_email, role, new_group_requests)
                    )
                self.load_c()
                show_popup("Success", f"3 group tuition requests added to {user_email}")
                return

            cloud_profile = db.get_all_from_cloud(profile_path).get(sanitized_email, {})
            current_credits = 0
            for source in (cloud_user, cloud_profile):
                if isinstance(source, dict) and source.get("credits") is not None:
                    try:
                        current_credits = int(source.get("credits"))
                        break
                    except (TypeError, ValueError):
                        pass

            new_credits = current_credits + 10

            # 1. Mark the request as approved in the purchase log
            db.save_to_cloud("credit_purchases", firebase_key, {"status": "approved"})

            # 2. Update credits in both places used by the app
            db.save_to_cloud(profile_path, sanitized_email, {"credits": new_credits})
            db.save_to_cloud("users", sanitized_email, {"credits": new_credits, "role": role})

            # 3. Update local SQLite for offline speed
            updated = db.query("UPDATE users SET credits = ? WHERE email=?", (new_credits, user_email))
            if not updated:
                db.query(
                    "INSERT INTO users (email, password, role, is_verified, credits) VALUES (?, '', ?, 1, ?)",
                    (user_email, role, new_credits)
                )

            self.load_c()
            show_popup("Success", f"10 Credits added to {role} {user_email}")

        except Exception as e:
            print(f"Sync Error: {e}")

    # --- TAB 1: MANAGE USERS ---
    def load_m(self, q=""):
        self.gl_m.clear_widgets()
        for role, table in [('tutor', 'tutor_profiles'), ('student', 'student_profiles')]:
            sql = f"SELECT * FROM {table}"
            params = ()
            if q:
                sql += " WHERE LOWER(name) LIKE ? OR LOWER(email) LIKE ?"
                params = (f"%{q}%", f"%{q}%")

            data = db.query(sql, params)
            for d in data:
                row = BoxLayout(
                    orientation='vertical',
                    size_hint_y=None,
                    height=dp(108),
                    padding=[dp(12), dp(8), dp(12), dp(8)],
                    spacing=dp(8)
                )
                set_rounded_panel(row, CARD, 12)
                info = Label(
                    text=f"[b]{d.get('name') or 'New User'}[/b]\n{role.upper()}  |  {d.get('status') or 'pending'}",
                    markup=True,
                    color=TEXT,
                    font_size='13sp',
                    halign='left',
                    valign='middle',
                    size_hint_y=None,
                    height=dp(42),
                    text_size=(Window.width - dp(52), None)
                )
                row.add_widget(info)
                actions = BoxLayout(size_hint_y=None, height=dp(40), spacing=dp(8))
                v_btn = themed_button("VIEW", PRIMARY, 38)
                v_btn.bind(
                    on_press=lambda x, dt=d: show_popup("Details", f"Email: {dt['email']}\nPhone: {dt['phone']}"))
                d_btn = themed_button("DEL", DANGER, 38)
                d_btn.bind(on_press=lambda x, e=d['email'], t=table: self.delete_user(t, e))
                actions.add_widget(v_btn)
                actions.add_widget(d_btn)
                row.add_widget(actions)
                self.gl_m.add_widget(row)

    def delete_user(self, table, email):
        db.query(f"DELETE FROM {table} WHERE email=?", (email,))
        self.load_m()

    # --- TAB 2: VERIFY USERS ---
    def load_v(self):
        self.g2.clear_widgets()
        # FETCH FROM CLOUD instead of db.query
        for role, table in [('tutor', 'tutor_profiles'), ('student', 'student_profiles')]:
            # This fetches the master list from your Firebase URL
            cloud_data = db.get_all_from_cloud(table)

            if not cloud_data or cloud_data == "null":
                continue

            for email_key, d in cloud_data.items():
                if d.get('status') == 'pending':
                    user_email = d.get('email', email_key.replace('_', '.'))

                    # Create the UI row for this user
                    row = BoxLayout(
                        orientation='vertical',
                        size_hint_y=None,
                        height=dp(112),
                        padding=[dp(12), dp(8), dp(12), dp(8)],
                        spacing=dp(8)
                    )
                    set_rounded_panel(row, (0.92, 0.97, 1, 1), 12)
                    row.add_widget(Label(
                        text=f"[b]{d.get('name', 'New')}[/b]\n{role.upper()}  |  pending",
                        markup=True,
                        color=TEXT,
                        font_size='13sp',
                        halign='left',
                        valign='middle',
                        size_hint_y=None,
                        height=dp(44),
                        text_size=(Window.width - dp(52), None)
                    ))

                    actions = BoxLayout(size_hint_y=None, height=dp(40), spacing=dp(8))
                    view_btn = themed_button("VIEW", PRIMARY, 38)
                    view_btn.bind(on_press=lambda x, t=table, e=user_email, r=role, data=d:
                    self.show_verify_details(t, e, r, data))

                    app_btn = themed_button("APPROVE", (0, 0.6, 0.3, 1), 38)
                    # Pass the cloud data directly to the approval function
                    app_btn.bind(on_press=lambda x, t=table, e=user_email, r=role, data=d:
                    self.approve_user_now(t, e, r, data))
                    actions.add_widget(view_btn)
                    actions.add_widget(app_btn)
                    row.add_widget(actions)
                    self.g2.add_widget(row)

    def show_verify_details(self, table, email, role, data):
        details = BoxLayout(orientation='vertical', padding=15, spacing=10)
        set_rounded_panel(details)

        title = Label(
            text=f"{role.upper()} DETAILS",
            color=PRIMARY,
            bold=True,
            font_size='18sp',
            size_hint_y=None,
            height=dp(35)
        )
        details.add_widget(title)

        fields = [
            ("Name", data.get("name")),
            ("Email", data.get("email", email)),
            ("Phone", data.get("phone")),
            ("House No", data.get("house_no")),
            ("Street", data.get("street")),
            ("Landmark", data.get("landmark")),
            ("Area", data.get("area")),
            ("City", data.get("city")),
            ("Pincode", data.get("pincode")),
            ("Class", data.get("class")),
            ("Subjects", data.get("subjects")),
            ("Qualification", data.get("qualification")),
            ("Experience", data.get("experience")),
            ("Tuition Mode", data.get("tuition_mode")),
            ("ID File", data.get("aadhar_filename") or data.get("aadhar_path")),
        ]

        text = "\n".join(
            f"[b]{label}:[/b] {value}"
            for label, value in fields
            if value not in (None, "")
        )

        info = Label(
            text=text or "No details found.",
            markup=True,
            color=(0, 0, 0, 1),
            halign='left',
            valign='top',
            size_hint_y=None
        )
        info.bind(
            width=lambda instance, value: setattr(instance, 'text_size', (value, None)),
            texture_size=lambda instance, value: setattr(instance, 'height', value[1] + dp(20))
        )

        sc = ScrollView()
        sc.add_widget(info)
        details.add_widget(sc)

        btns = BoxLayout(size_hint_y=None, height=dp(50), spacing=10)
        id_btn = themed_button("OPEN ID", PRIMARY, 45)
        approve_btn = themed_button("APPROVE", SUCCESS, 45)
        close_btn = themed_button("CLOSE", DANGER, 45)

        popup = Popup(title="Review User", content=details, size_hint=(0.92, 0.88))
        id_btn.bind(on_press=lambda x: self.open_id_file(data))
        approve_btn.bind(on_press=lambda x: [popup.dismiss(), self.approve_user_now(table, email, role, data)])
        close_btn.bind(on_press=popup.dismiss)

        btns.add_widget(id_btn)
        btns.add_widget(approve_btn)
        btns.add_widget(close_btn)
        details.add_widget(btns)
        popup.open()

    def open_id_file(self, data):
        data = data or {}
        path = data.get("aadhar_path")

        encoded = data.get("aadhar_data")
        if encoded:
            try:
                filename = data.get("aadhar_filename") or "id_document.pdf"
                safe_name = "".join(ch for ch in filename if ch.isalnum() or ch in (" ", ".", "_", "-")).strip()
                if not safe_name:
                    safe_name = "id_document.pdf"

                target_dir = os.path.join(App.get_running_app().user_data_dir, "view_ids")
                os.makedirs(target_dir, exist_ok=True)
                temp_path = os.path.join(target_dir, safe_name)

                with open(temp_path, "wb") as f:
                    f.write(base64.b64decode(encoded))

                self.open_local_file(temp_path)
                return
            except Exception as e:
                show_popup("Open Failed", f"Could not open cloud ID file: {e}")
                return

        if not path:
            show_popup("No ID", "No ID file path was saved for this user.")
            return

        path = str(path)
        if path.startswith(("http://", "https://")):
            webbrowser.open(path)
            return

        if not os.path.exists(path):
            show_popup(
                "File Not Found",
                f"The saved ID path is not available on this computer:\n{path}\n\nUpload files must be stored in a shared/cloud location for admin viewing on another device."
            )
            return

        self.open_local_file(path)

    def open_local_file(self, path):
        try:
            if platform == 'win':
                os.startfile(path)
            else:
                webbrowser.open(path)
        except Exception:
            show_popup(
                "Cannot Open ID",
                "This device has no app available to open the ID file. Please install a PDF/image viewer or open it from the admin computer."
            )

    def approve_user_now(self, table, email, role, full_data):
        # 1. Update the status in the data dictionary
        full_data['status'] = 'approved'

        # 2. Save 'approved' status back to Firebase Profile (Student or Tutor)
        if db.save_to_cloud(table, email, full_data):

            # 3. CRITICAL: Update the 'users' node so the student's phone allows login
            # This is what the login screen checks!
            db.save_to_cloud("users", email, {"status": "approved", "is_verified": 1})

            # 4. Sync the full profile locally; do not overwrite details with email/status only.
            if table == "student_profiles":
                sync_student_profile_to_local(full_data)
            else:
                sync_tutor_profile_to_local(full_data)

            show_popup("Success", f"{email} approved and synced to Cloud!")
            self.on_enter()  # Refresh the lists
        else:
            show_popup("Error", "Cloud sync failed. Check internet.")

    # --- TAB 4: BROADCAST ---
    def send_b(self, role):
        txt = self.off_in.text.strip()
        if not txt:
            show_popup("Error", "Please type a message first.")
            return

        broadcast_id = db.query(
            "INSERT INTO admin_broadcasts (target_role, message_text) VALUES (?,?)",
            (role, txt)
        )
        saved = db.query("SELECT * FROM admin_broadcasts WHERE id=?", (broadcast_id,), fetchone=True)

        cloud_ok = False
        if saved:
            cloud_key = f"{role}_{broadcast_id}"
            cloud_ok = db.save_to_cloud("admin_broadcasts", cloud_key, saved)

        self.off_in.text = ""
        if cloud_ok:
            show_popup("Done", f"Broadcast sent to all {role}s")
        else:
            show_popup("Saved Locally", "Message saved on this device, but cloud sync failed. Check internet.")


import os
from kivy.app import App
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.clock import Clock


class MyTutorApp(MDApp):
    title = "MyGuru"
    icon = "assets/watermark_logo.png"

    def build(self):
        self.theme_cls.primary_palette = "Teal"
        self.theme_cls.theme_style = "Light"

        # 1. Initialize the manager HERE
        # This allows the Database class to call App.get_running_app() successfully
        from database import Database
        self.db_manager = Database()

        sm = ScreenManager()

        # Auth Screens
        sm.add_widget(Login(name='login'))
        sm.add_widget(ResetPassword(name='reset_password'))
        sm.add_widget(Signup(name='signup'))
        sm.add_widget(VerifyEmail(name='verify_email'))

        # Registration Forms
        sm.add_widget(StudentForm(name='student_form'))
        sm.add_widget(TutorForm(name='tutor_form'))

        # Portals
        sm.add_widget(StudentPortal(name='student_portal'))
        sm.add_widget(TutorPortal(name='tutor_portal'))

        sm.add_widget(AdminDashboard(name='admin_screen'))
        sm.add_widget(Screen(name='qr_scanner'))

        return sm

    def on_start(self):
        # Using a small delay (0.5) ensures the UI is visible
        # before the heavy database work begins.
        Clock.schedule_once(lambda dt: self.initialize_database(), 0.5)

    def initialize_database(self):
        try:
            # This triggers the path logic we wrote (User Data Dir on Android)
            self.db_manager.setup_db()
            print("--- DATABASE INITIALIZED SUCCESSFULLY ---")
        except Exception as e:
            print(f"--- DATABASE ERROR: {e} ---")


if __name__ == '__main__':
    MyTutorApp().run()
