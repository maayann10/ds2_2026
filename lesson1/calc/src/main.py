from dataclasses import field
import math
import random
import flet as ft


@ft.control
class CalcButton(ft.Button):
    expand: int = field(default_factory=lambda: 1)
    height: int = 50
    style: ft.ButtonStyle = field(
        default_factory=lambda: ft.ButtonStyle(
            padding=ft.Padding.symmetric(horizontal=2, vertical=0),
            shape=ft.RoundedRectangleBorder(radius=25),
        )
    )


@ft.control
class DigitButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.WHITE_24
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.ORANGE
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ExtraActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.WHITE_24
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class SciButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.WHITE_12
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class CalculatorApp(ft.Container):
    def init(self):
        self.memory = 0.0
        self.is_second = False
        self.angle_mode = "Rad"
        self.reset()

        self.width = 860
        self.bgcolor = ft.Colors.BLACK
        self.border_radius = ft.BorderRadius.all(20)
        self.padding = 20

        self.result = ft.Text(value="0", color=ft.Colors.WHITE, size=44)

        self.btn_2nd = SciButton(content="2nd", on_click=self.button_clicked)
        self.btn_exp = SciButton(content="eˣ", on_click=self.button_clicked)
        self.btn_ten_pow = SciButton(content="10ˣ", on_click=self.button_clicked)
        self.btn_ln = SciButton(content="ln", on_click=self.button_clicked)
        self.btn_log10 = SciButton(content="log₁₀", on_click=self.button_clicked)
        self.btn_sin = SciButton(content="sin", on_click=self.button_clicked)
        self.btn_cos = SciButton(content="cos", on_click=self.button_clicked)
        self.btn_tan = SciButton(content="tan", on_click=self.button_clicked)
        self.btn_sinh = SciButton(content="sinh", on_click=self.button_clicked)
        self.btn_cosh = SciButton(content="cosh", on_click=self.button_clicked)
        self.btn_tanh = SciButton(content="tanh", on_click=self.button_clicked)
        self.btn_rad = SciButton(content="Rad", on_click=self.button_clicked)

        self.content = ft.Column(
            spacing=8,
            controls=[
                ft.Row(
                    controls=[self.result],
                    alignment=ft.MainAxisAlignment.END,
                ),
                
                ft.Row(
                    spacing=8,
                    controls=[
                        SciButton(content="(", on_click=self.button_clicked),
                        SciButton(content=")", on_click=self.button_clicked),
                        SciButton(content="mc", on_click=self.button_clicked),
                        SciButton(content="m+", on_click=self.button_clicked),
                        SciButton(content="m-", on_click=self.button_clicked),
                        SciButton(content="mr", on_click=self.button_clicked),
                        ExtraActionButton(content="⌫", on_click=self.button_clicked),
                        ExtraActionButton(content="AC", on_click=self.button_clicked),
                        ExtraActionButton(content="%", on_click=self.button_clicked),
                        ActionButton(content="/", on_click=self.button_clicked),
                    ],
                ),
                
                ft.Row(
                    spacing=8,
                    controls=[
                        self.btn_2nd,
                        SciButton(content="x²", on_click=self.button_clicked),
                        SciButton(content="x³", on_click=self.button_clicked),
                        SciButton(content="xʸ", on_click=self.button_clicked),
                        self.btn_exp,
                        self.btn_ten_pow,
                        DigitButton(content="7", on_click=self.button_clicked),
                        DigitButton(content="8", on_click=self.button_clicked),
                        DigitButton(content="9", on_click=self.button_clicked),
                        ActionButton(content="*", on_click=self.button_clicked),
                    ],
                ),
                
                ft.Row(
                    spacing=8,
                    controls=[
                        SciButton(content="1/x", on_click=self.button_clicked),
                        SciButton(content="²√x", on_click=self.button_clicked),
                        SciButton(content="³√x", on_click=self.button_clicked),
                        SciButton(content="ʸ√x", on_click=self.button_clicked),
                        self.btn_ln,
                        self.btn_log10,
                        DigitButton(content="4", on_click=self.button_clicked),
                        DigitButton(content="5", on_click=self.button_clicked),
                        DigitButton(content="6", on_click=self.button_clicked),
                        ActionButton(content="-", on_click=self.button_clicked),
                    ],
                ),
                
                ft.Row(
                    spacing=8,
                    controls=[
                        SciButton(content="x!", on_click=self.button_clicked),
                        self.btn_sin,
                        self.btn_cos,
                        self.btn_tan,
                        SciButton(content="e", on_click=self.button_clicked),
                        SciButton(content="EE", on_click=self.button_clicked),
                        DigitButton(content="1", on_click=self.button_clicked),
                        DigitButton(content="2", on_click=self.button_clicked),
                        DigitButton(content="3", on_click=self.button_clicked),
                        ActionButton(content="+", on_click=self.button_clicked),
                    ],
                ),
                
                ft.Row(
                    spacing=8,
                    controls=[
                        SciButton(content="Rand", on_click=self.button_clicked),
                        self.btn_sinh,
                        self.btn_cosh,
                        self.btn_tanh,
                        SciButton(content="π", on_click=self.button_clicked),
                        self.btn_rad,
                        DigitButton(content="+/-", on_click=self.button_clicked),
                        DigitButton(content="0", on_click=self.button_clicked),
                        DigitButton(content=".", on_click=self.button_clicked),
                        ActionButton(content="=", on_click=self.button_clicked),
                    ],
                ),
            ],
        )

    def _toggle_second(self):
        self.is_second = not self.is_second
        self.btn_2nd.bgcolor = (
            ft.Colors.WHITE_38 if self.is_second else ft.Colors.WHITE_12
        )
        if self.is_second:
            self.btn_exp.content = "yˣ"
            self.btn_ten_pow.content = "2ˣ"
            self.btn_ln.content = "logᵧ"
            self.btn_log10.content = "log₂"
            self.btn_sin.content = "sin⁻¹"
            self.btn_cos.content = "cos⁻¹"
            self.btn_tan.content = "tan⁻¹"
            self.btn_sinh.content = "sinh⁻¹"
            self.btn_cosh.content = "cosh⁻¹"
            self.btn_tanh.content = "tanh⁻¹"
        else:
            self.btn_exp.content = "eˣ"
            self.btn_ten_pow.content = "10ˣ"
            self.btn_ln.content = "ln"
            self.btn_log10.content = "log₁₀"
            self.btn_sin.content = "sin"
            self.btn_cos.content = "cos"
            self.btn_tan.content = "tan"
            self.btn_sinh.content = "sinh"
            self.btn_cosh.content = "cosh"
            self.btn_tanh.content = "tanh"

    def _get_current_float(self) -> float:
        try:
            return float(self.result.value)
        except ValueError:
            return 0.0

    def _to_radians(self, angle: float) -> float:
        return math.radians(angle) if self.angle_mode == "Deg" else angle

    def _from_radians(self, rad: float) -> float:
        return math.degrees(rad) if self.angle_mode == "Deg" else rad

    def _clean_number(self, num: float):
        if math.isnan(num) or math.isinf(num):
            return "Error"
        if abs(num) < 1e-12:
            num = 0.0
        return self.format_number(round(num, 10))

    def _commit_pending_binary(self):
        if self.pending_op is not None and not self.new_operand:
            cur = self._get_current_float()
            if self.pending_op == "xʸ":
                res = self._clean_number(self.operand1 ** cur)
            elif self.pending_op == "yˣ":
                res = self._clean_number(cur ** self.operand1)
            elif self.pending_op == "ʸ√x":
                if cur == 0:
                    res = "Error"
                else:
                    res = self._clean_number(self.operand1 ** (1.0 / cur))
            elif self.pending_op == "logᵧ":
                if self.operand1 <= 0 or cur <= 0 or cur == 1:
                    res = "Error"
                else:
                    res = self._clean_number(math.log(self.operand1, cur))
            elif self.pending_op == "EE":
                res = self._clean_number(self.operand1 * (10 ** int(cur)))
            else:
                res = self.calculate(self.operand1, cur, self.pending_op)

            self.result.value = str(res)
            if res != "Error":
                self.operand1 = float(res)
            self.pending_op = None

    def button_clicked(self, e):
        data = e.control.content
        print(f"Button clicked with data = {data}")

        if data == "AC" or (self.result.value == "Error" and data != "⌫"):
            self.result.value = "0"
            self.reset()
            self.update()
            return

        if data == "⌫":
            if (
                self.result.value == "Error"
                or self.new_operand
                or len(self.result.value) <= 1
            ):
                self.result.value = "0"
                self.new_operand = True
            else:
                self.result.value = self.result.value[:-1]
                if self.result.value in ("", "-"):
                    self.result.value = "0"
            self.update()
            return

        if data == "2nd":
            self._toggle_second()
            self.update()
            return

        if data == "Rad":
            self.angle_mode = "Deg" if self.angle_mode == "Rad" else "Rad"
            self.btn_rad.content = self.angle_mode
            self.update()
            return

        # メモリ操作
        if data == "mc":
            self.memory = 0.0
            self.update()
            return
        if data == "mr":
            self.result.value = str(self.format_number(self.memory))
            self.new_operand = True
            self.update()
            return
        if data == "m+":
            self.memory += self._get_current_float()
            self.new_operand = True
            self.update()
            return
        if data == "m-":
            self.memory -= self._get_current_float()
            self.new_operand = True
            self.update()
            return

        # 定数・乱数
        if data == "π":
            self.result.value = str(self.format_number(round(math.pi, 10)))
            self.new_operand = False
            self.update()
            return
        if data == "e":
            self.result.value = str(self.format_number(round(math.e, 10)))
            self.new_operand = False
            self.update()
            return
        if data == "Rand":
            self.result.value = str(round(random.random(), 10))
            self.new_operand = False
            self.update()
            return

        # 括弧
        if data == "(":
            self.paren_stack.append((self.operand1, self.operator, self.pending_op))
            self.operand1 = 0
            self.operator = "+"
            self.pending_op = None
            self.result.value = "0"
            self.new_operand = True
            self.update()
            return
        if data == ")":
            self._commit_pending_binary()
            val = self._get_current_float()
            if self.paren_stack:
                prev_op1, prev_oper, prev_pending = self.paren_stack.pop()
                self.operand1 = prev_op1
                self.operator = prev_oper
                self.pending_op = prev_pending
                self.result.value = str(val)
                self.new_operand = False
            self.update()
            return

        # 数字・小数点
        if data in ("1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "."):
            if data == "." and "." in self.result.value and not self.new_operand:
                self.update()
                return
            if self.result.value == "0" or self.new_operand:
                self.result.value = "0." if data == "." else data
                self.new_operand = False
            else:
                self.result.value = self.result.value + data
            self.update()
            return

        # 2項科学演算 & EE
        if data in ("xʸ", "yˣ", "ʸ√x", "logᵧ", "EE"):
            self._commit_pending_binary()
            self.operand1 = self._get_current_float()
            self.pending_op = data
            self.new_operand = True
            self.update()
            return

        # 単項科学演算
        if data in (
            "x²",
            "x³",
            "eˣ",
            "10ˣ",
            "2ˣ",
            "1/x",
            "²√x",
            "³√x",
            "ln",
            "log₁₀",
            "log₂",
            "x!",
            "sin",
            "cos",
            "tan",
            "sin⁻¹",
            "cos⁻¹",
            "tan⁻¹",
            "sinh",
            "cosh",
            "tanh",
            "sinh⁻¹",
            "cosh⁻¹",
            "tanh⁻¹",
        ):
            res = self.calculate_scientific(data, self._get_current_float())
            self.result.value = str(res)
            self.new_operand = True
            self.update()
            return

        # 四則演算
        if data in ("+", "-", "*", "/"):
            if self.pending_op is not None:
                self._commit_pending_binary()
            self.result.value = str(
                self.calculate(
                    self.operand1, self._get_current_float(), self.operator
                )
            )
            self.operator = data
            if self.result.value == "Error":
                self.operand1 = 0
            else:
                self.operand1 = float(self.result.value)
            self.new_operand = True
            self.update()
            return

        # イコール
        if data == "=":
            if self.pending_op is not None:
                self._commit_pending_binary()
                self.new_operand = True
            else:
                self.result.value = str(
                    self.calculate(
                        self.operand1, self._get_current_float(), self.operator
                    )
                )
                self.reset()
            self.update()
            return

        # パーセント
        if data == "%":
            self.result.value = str(
                self.format_number(self._get_current_float() / 100)
            )
            self.new_operand = True
            self.update()
            return

        # 符号反転
        if data == "+/-":
            cur = self._get_current_float()
            if cur > 0:
                self.result.value = "-" + str(self.format_number(cur))
            elif cur < 0:
                self.result.value = str(self.format_number(abs(cur)))
            self.update()
            return

        self.update()

    def calculate_scientific(self, func: str, value: float):
        try:
            if func == "x²":
                return self._clean_number(value ** 2)
            elif func == "x³":
                return self._clean_number(value ** 3)
            elif func == "eˣ":
                return self._clean_number(math.exp(value))
            elif func == "10ˣ":
                return self._clean_number(10 ** value)
            elif func == "2ˣ":
                return self._clean_number(2 ** value)
            elif func == "1/x":
                if value == 0:
                    return "Error"
                return self._clean_number(1.0 / value)
            elif func == "²√x":
                if value < 0:
                    return "Error"
                return self._clean_number(math.sqrt(value))
            elif func == "³√x":
                return self._clean_number(
                    math.copysign(abs(value) ** (1.0 / 3.0), value)
                )
            elif func == "ln":
                if value <= 0:
                    return "Error"
                return self._clean_number(math.log(value))
            elif func == "log₁₀":
                if value <= 0:
                    return "Error"
                return self._clean_number(math.log10(value))
            elif func == "log₂":
                if value <= 0:
                    return "Error"
                return self._clean_number(math.log2(value))
            elif func == "x!":
                if value < 0 or value % 1 != 0 or value > 170:
                    return "Error"
                return math.factorial(int(value))
            elif func == "sin":
                return self._clean_number(math.sin(self._to_radians(value)))
            elif func == "cos":
                return self._clean_number(math.cos(self._to_radians(value)))
            elif func == "tan":
                rad = self._to_radians(value)
                if math.isclose(math.cos(rad), 0.0, abs_tol=1e-12):
                    return "Error"
                return self._clean_number(math.tan(rad))
            elif func == "sin⁻¹":
                if value < -1 or value > 1:
                    return "Error"
                return self._clean_number(self._from_radians(math.asin(value)))
            elif func == "cos⁻¹":
                if value < -1 or value > 1:
                    return "Error"
                return self._clean_number(self._from_radians(math.acos(value)))
            elif func == "tan⁻¹":
                return self._clean_number(self._from_radians(math.atan(value)))
            elif func == "sinh":
                return self._clean_number(math.sinh(value))
            elif func == "cosh":
                return self._clean_number(math.cosh(value))
            elif func == "tanh":
                return self._clean_number(math.tanh(value))
            elif func == "sinh⁻¹":
                return self._clean_number(math.asinh(value))
            elif func == "cosh⁻¹":
                if value < 1:
                    return "Error"
                return self._clean_number(math.acosh(value))
            elif func == "tanh⁻¹":
                if value <= -1 or value >= 1:
                    return "Error"
                return self._clean_number(math.atanh(value))
            return "Error"
        except (ValueError, OverflowError):
            return "Error"

    def format_number(self, num):
        if isinstance(num, str):
            return num
        if num % 1 == 0:
            return int(num)
        return num

    def calculate(self, operand1, operand2, operator):
        if operator == "+":
            return self.format_number(operand1 + operand2)
        elif operator == "-":
            return self.format_number(operand1 - operand2)
        elif operator == "*":
            return self.format_number(operand1 * operand2)
        elif operator == "/":
            if operand2 == 0:
                return "Error"
            else:
                return self.format_number(operand1 / operand2)

    def reset(self):
        self.operator = "+"
        self.operand1 = 0
        self.pending_op = None
        self.paren_stack = []
        self.new_operand = True


def main(page: ft.Page):
    page.title = "Appleの電卓のパクリ"
    calc = CalculatorApp()
    page.add(calc)


if __name__ == "__main__":
    ft.run(main)