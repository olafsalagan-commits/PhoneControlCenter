from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

class PhoneControlCenter(App):
    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        title = Label(
            text="PHONE CONTROL CENTER",
            font_size=25
        )

        flashlight = Button(
            text="FLASHLIGHT",
            font_size=22
        )

        layout.add_widget(title)
        layout.add_widget(flashlight)

        return layout

PhoneControlCenter().run()
