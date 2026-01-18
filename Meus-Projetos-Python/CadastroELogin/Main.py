from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.properties import ObjectProperty
from kivy.uix.popup import Popup
from kivy.uix.label import Label

from database import DataBase


# ---------------- CREATE ACCOUNT ----------------
class CreateAccountWindow(Screen):
    namee = ObjectProperty(None)
    email = ObjectProperty(None)
    password = ObjectProperty(None)

    def submit(self):
        if self.namee.text and self.email.text and self.password.text:
            if "@" in self.email.text and "." in self.email.text:
                db.add_user(
                    self.email.text,
                    self.password.text,
                    self.namee.text
                )
                self.reset()
                self.manager.current = "login"
            else:
                invalidForm()
        else:
            invalidForm()

    def back_to_login(self):
        self.reset()
        self.manager.current = "login"

    def reset(self):
        self.namee.text = ""
        self.email.text = ""
        self.password.text = ""


# ---------------- LOGIN ----------------
class LoginWindow(Screen):
    email = ObjectProperty(None)
    password = ObjectProperty(None)

    def loginBtn(self):
        if db.validate(self.email.text, self.password.text):
            MainWindow.current_user = self.email.text
            self.reset()
            self.manager.current = "main"
        else:
            invalidLogin()

    def go_to_create(self):
        self.reset()
        self.manager.current = "create"

    def reset(self):
        self.email.text = ""
        self.password.text = ""


# ---------------- MAIN ----------------
class MainWindow(Screen):
    name_label = ObjectProperty(None)
    email_label = ObjectProperty(None)
    created_label = ObjectProperty(None)

    current_user = ""

    def on_enter(self):
        password, name, created = db.get_user(self.current_user)
        self.name_label.text = f"Nome: {name}"
        self.email_label.text = f"Email: {self.current_user}"
        self.created_label.text = f"Criado em: {created}"

    def logout(self):
        self.manager.current = "login"


# ---------------- POPUPS ----------------
def invalidLogin():
    Popup(
        title="Erro",
        content=Label(text="Email ou senha inválidos"),
        size_hint=(None, None),
        size=(300, 200)
    ).open()


def invalidForm():
    Popup(
        title="Erro",
        content=Label(text="Preencha todos os campos corretamente"),
        size_hint=(None, None),
        size=(300, 200)
    ).open()


# ---------------- APP ----------------
Builder.load_file("mk.kv")

sm = ScreenManager()
db = DataBase("users.txt")

sm.add_widget(LoginWindow(name="login"))
sm.add_widget(CreateAccountWindow(name="create"))
sm.add_widget(MainWindow(name="main"))

sm.current = "login"


class MyMainApp(App):
    def build(self):
        return sm


if __name__ == "__main__":
    MyMainApp().run()
