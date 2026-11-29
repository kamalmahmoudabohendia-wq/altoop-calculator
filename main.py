from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window

Window.clearcolor = (0.06, 0.07, 0.10, 1)

class Calculator(App):
    def build(self):
        self.expression = ""
        main = BoxLayout(orientation="vertical", padding=12, spacing=10)

        title = Label(
            text="ALTOOP CALCULATOR",
            font_size=24,
            color=(0.2, 0.8, 1, 1),
            size_hint_y=0.15
        )
        main.add_widget(title)

        self.display = Label(
            text="0",
            font_size=42,
            halign="right",
            valign="middle",
            size_hint_y=0.25
        )
        self.display.bind(size=self.display.setter("text_size"))
        main.add_widget(self.display)

        buttons = GridLayout(cols=4, spacing=8)
        keys = [
            "AC", "DEL", "%", "÷",
            "7", "8", "9", "×",
            "4", "5", "6", "-",
            "1", "2", "3", "+",
            "00", "0", ".", "="
        ]

        for key in keys:
            color = (0.15, 0.18, 0.25, 1)
            if key in ["÷", "×", "-", "+", "="]:
                color = (0.0, 0.55, 0.85, 1)
            elif key in ["AC", "DEL", "%"]:
                color = (0.8, 0.25, 0.3, 1)

            btn = Button(
                text=key,
                font_size=25,
                background_normal="",
                background_color=color
            )
            btn.bind(on_press=self.press)
            buttons.add_widget(btn)

        main.add_widget(buttons)
        return main

    def press(self, instance):
        key = instance.text

        if key == "AC":
            self.expression = ""
        elif key == "DEL":
            self.expression = self.expression[:-1]
        elif key == "=":
            try:
                exp = self.expression.replace("×", "*").replace("÷", "/")
                allowed = set("0123456789.+-*/() ")
                if not exp or any(ch not in allowed for ch in exp):
                    raise ValueError("Invalid expression")
                result = eval(exp, {"__builtins__": {}}, {})
                self.expression = str(result)
            except Exception:
                self.expression = ""
                self.display.text = "Error"
                return
        elif key == "%":
            try:
                self.expression = str(float(self.expression) / 100)
            except Exception:
                self.expression = ""
        else:
            self.expression += key

        self.display.text = self.expression or "0"

Calculator().run()
