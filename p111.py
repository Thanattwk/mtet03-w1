import tkinter as tk
from tkinter import messagebox

class ModernCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Modern Calculator")
        self.root.geometry("360x520")
        self.root.configure(bg="#17171c") # พื้นหลังสีเทาเข้มเกือบดำ
        self.root.resizable(False, False)

        self.expression = ""

        # ส่วนแสดงผล (Display)
        self.display_frame = tk.Frame(self.root, bg="#17171c", padx=20, pady=20)
        self.display_frame.pack(expand=True, fill="both")

        # ประวัติคำนวณตัวเล็กด้านบน
        self.history_label = tk.Label(self.display_frame, text="", anchor="e", font=("Helvetica", 14), bg="#17171c", fg="#747477")
        self.history_label.pack(fill="x", pady=(10, 0))

        # ผลลัพธ์ตัวใหญ่ด้านล่าง
        self.result_label = tk.Label(self.display_frame, text="0", anchor="e", font=("Helvetica", 36, "bold"), bg="#17171c", fg="#ffffff")
        self.result_label.pack(fill="x")

        # ส่วนของปุ่มกด (Buttons)
        self.buttons_frame = tk.Frame(self.root, bg="#17171c", padx=10, pady=10)
        self.buttons_frame.pack(expand=True, fill="both")

        # กำหนดปุ่มและตำแหน่งการวาง (Layout)
        buttons = [
            ('C', 0, 0, '#4e4e54', '#ffffff'), ('+/-', 0, 1, '#4e4e54', '#ffffff'), ('%', 0, 2, '#4e4e54', '#ffffff'), ('/', 0, 3, '#ff9f0a', '#ffffff'),
            ('7', 1, 0, '#2c2c30', '#ffffff'), ('8', 1, 1, '#2c2c30', '#ffffff'), ('9', 1, 2, '#2c2c30', '#ffffff'), ('*', 1, 3, '#ff9f0a', '#ffffff'),
            ('4', 2, 0, '#2c2c30', '#ffffff'), ('5', 2, 1, '#2c2c30', '#ffffff'), ('6', 2, 2, '#2c2c30', '#ffffff'), ('-', 2, 3, '#ff9f0a', '#ffffff'),
            ('1', 3, 0, '#2c2c30', '#ffffff'), ('2', 3, 1, '#2c2c30', '#ffffff'), ('3', 3, 2, '#2c2c30', '#ffffff'), ('+', 3, 3, '#ff9f0a', '#ffffff'),
            ('0', 4, 0, '#2c2c30', '#ffffff'), ('.', 4, 2, '#2c2c30', '#ffffff'), ('=', 4, 3, '#ff9f0a', '#ffffff')
        ]

        # ตั้งค่าอัตราส่วนของตารางปุ่มกด
        for i in range(5):
            self.buttons_frame.rowconfigure(i, weight=1, minsize=70)
        for i in range(4):
            self.buttons_frame.columnconfigure(i, weight=1, minsize=70)

        self.create_buttons(buttons)
        self.bind_keys()

    def create_buttons(self, buttons):
        for text, row, col, bg_color, fg_color in buttons:
            # กรณีปุ่มเลข 0 ให้ขยายยาว 2 ช่อง
            colspan = 2 if text == '0' else 1
            
            btn = tk.Button(
                self.buttons_frame, text=text, font=("Helvetica", 18), 
                bg=bg_color, fg=fg_color, activebackground=self.lighten_color(bg_color),
                activeforeground=fg_color, bd=0, relief="flat"
            )
            btn.grid(row=row, column=col, columnspan=colspan, sticky="nsew", padx=5, pady=5)
            
            # ลิงก์คำสั่งปุ่มกด
            btn.configure(command=lambda t=text: self.on_button_click(t))
            
            # ใส่เอฟเฟกต์เปลี่ยนสีเมื่อเมาส์ชี้ (Hover Effect)
            btn.bind("<Enter>", lambda e, b=btn, c=bg_color: b.configure(bg=self.lighten_color(c)))
            btn.bind("<Leave>", lambda e, b=btn, c=bg_color: b.configure(bg=c))

    def on_button_click(self, char):
        if char == 'C':
            self.expression = ""
            self.history_label.config(text="")
            self.result_label.config(text="0")
        elif char == '=':
            self.calculate()
        elif char == '+/-':
            try:
                if self.expression:
                    if self.expression[0] == '-':
                        self.expression = self.expression[1:]
                    else:
                        self.expression = '-' + self.expression
                    self.result_label.config(text=self.expression)
            except Exception:
                pass
        elif char in ['+', '-', '*', '/', '%']:
            if self.expression and self.expression[-1] in ['+', '-', '*', '/', '%']:
                self.expression = self.expression[:-1] + char
            else:
                self.expression += char
            self.history_label.config(text=self.expression)
        else:
            if self.result_label.cget("text") == "0" and char != '.':
                self.expression = char
            else:
                self.expression += char
            self.result_label.config(text=self.expression)

    def calculate(self):
        try:
            # แทนค่าสัญลักษณ์เพื่อให้คำนวณผ่าน eval ได้แม่นยำ
            formatted_expr = self.expression.replace('%', '/100')
            result = str(eval(formatted_expr))
            
            # ถ้าเป็นเลขทศนิยมยาว ให้ตัดเหลือสูงสุด 4 ตำแหน่ง
            if '.' in result and len(result.split('.')[1]) > 4:
                result = f"{float(result):.4f}"
                
            self.history_label.config(text=self.expression + " =")
            self.result_label.config(text=result)
            self.expression = result
        except ZeroDivisionError:
            messagebox.showerror("Error", "ไม่สามารถหารด้วยศูนย์ได้")
            self.on_button_click('C')
        except Exception:
            messagebox.showerror("Error", "รูปแบบสมการไม่ถูกต้อง")
            self.on_button_click('C')

    def bind_keys(self):
        # ฟังก์ชันผูกปุ่มบนคีย์บอร์ดคอมพิวเตอร์เข้ากับโปรแกรม
        self.root.bind("<Key>", self.on_key_press)
        self.root.bind("<Return>", lambda e: self.calculate())
        self.root.bind("<BackSpace>", self.on_backspace)

    def on_key_press(self, event):
        char = event.char
        if char in '0123456789.+-*/%':
            self.on_button_click(char)

    def on_backspace(self, event):
        self.expression = self.expression[:-1]
        if self.expression == "":
            self.result_label.config(text="0")
        else:
            self.result_label.config(text=self.expression)

    def lighten_color(self, hex_color):
        # ฟังก์ชันคำนวณสีให้สว่างขึ้นสำหรับเอฟเฟกต์ Hover
        hex_color = hex_color.lstrip('#')
        rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        new_rgb = tuple(min(int(c * 1.25), 255) for c in rgb)
        return f'#{new_rgb[0]:02x}{new_rgb[1]:02x}{new_rgb[2]:02x}'

if __name__ == "__main__":
    root = tk.Tk()
    app = ModernCalculator(root)
    root.mainloop()
