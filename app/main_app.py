from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.list import MDList, OneLineListItem
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.dialog import MDDialog
from kivy.metrics import dp
from db.database import init_db, list_accounts, add_account

class MainScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # Layout principal
        layout = MDBoxLayout(orientation="vertical", spacing=dp(10), padding=dp(20))

        # Lista de cuentas
        self.account_list = MDList()
        self.load_accounts()

        # Botón agregar cuenta
        add_btn = MDRaisedButton(
            text="Agregar Cuenta",
            pos_hint={"center_x": 0.5},
            on_release=self.add_account_dialog
        )

        layout.add_widget(self.account_list)
        layout.add_widget(add_btn)
        self.add_widget(layout)

    def load_accounts(self):
        self.account_list.clear_widgets()
        accounts = list_accounts()
        for acc in accounts:
            item = OneLineListItem(
                text=f"{acc[1]} ({acc[2]}) - Vence: {acc[4]}"
            )
            self.account_list.add_widget(item)

    def add_account_dialog(self, instance):
        dialog = MDDialog(
            title="Agregar cuenta",
            text="(Por ahora prueba agregar cuentas desde consola)",
            size_hint=(0.8, 0.4),
            buttons=[
                MDRaisedButton(text="OK", on_release=lambda x: dialog.dismiss())
            ]
        )
        dialog.open()


class StreamNotifyApp(MDApp):
    def build(self):
        init_db()
        return MainScreen()

if __name__ == "__main__":
    StreamNotifyApp().run()
