import tkinter as tk
from tkinter import ttk
import keyboard
import ctypes
from pynput import mouse

class Overlay(tk.Toplevel):
    def __init__(self, master=None, percent=None, show_hp_bar=False, show_chat=False, height=None, width=None):
        super().__init__(master)
        self.percent = percent
        self.height = height
        self.width = width
        self.show_hp_bar = show_hp_bar
        self.show_chat = show_chat

        self._set_window_attrs()
        self.canvas = tk.Canvas(self, highlightthickness=0, bg="black")
        self.canvas.pack(fill="both", expand=True)

        self.after(50, self._redraw)
        self.after(50, self._make_clickthrough)

    def _redraw(self):
        self.canvas.delete("all")
        self._draw_circle()

        if self.show_hp_bar:
            self._draw_rectangle()

        if self.show_chat:
            self._draw_chat(self.height, self.width)

        # Draw based on eye state
        if hasattr(self.master, "eye"):
            eye_state = self.master.eye.get()
            if eye_state == "Left":
                self._draw_left()
            elif eye_state == "Right":
                self._draw_right()

    def update_hp_visibility(self, show_hp_bar):
        self.show_hp_bar = show_hp_bar
        self._redraw()

    def update_chat_visibility(self, show_chat, height=None, width=None):
        self.show_chat = show_chat
        self.height = height or self.height
        self.width = width or self.width
        self._redraw()

    def _set_window_attrs(self):
        self.title("Overlay")
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        self.geometry(f"{screen_width}x{screen_height}+0+0")
        self.update_idletasks()
        self.config(cursor="none", bg="black")
        self.focus_force()
        self.wm_attributes("-topmost", True)
        self.overrideredirect(True)
        self.wm_attributes("-transparentcolor", "white")

    def _make_clickthrough(self):
        try:
            hwnd = ctypes.windll.user32.GetParent(self.winfo_id())
            styles = ctypes.windll.user32.GetWindowLongW(hwnd, -20)
            styles |= 0x80000 | 0x20
            ctypes.windll.user32.SetWindowLongW(hwnd, -20, styles)
        except Exception as e:
            print("Clickthrough not supported on this OS:", e)

    def _draw_circle(self):
        w = self.winfo_width() or 400
        h = self.winfo_height() or 400
        diameter = w * self.percent / 100
        x0, y0 = (w - diameter) / 2, (h - diameter) / 2
        x1, y1 = x0 + diameter, y0 + diameter

        self.canvas.create_oval(x0, y0, x1, y1, fill="white", outline="white")

    def _draw_rectangle(self):
        screen_width, screen_height = self.winfo_screenwidth(), self.winfo_screenheight()
        w, h = screen_width * 0.37, screen_height * 0.1
        x0 = (screen_width - w) / 2
        x1 = x0 + w * 0.95
        y0, y1 = screen_height - h, screen_height - h / 3

        self.canvas.create_rectangle(x0, y0, x1, y1, fill="white", outline="white")

    def _draw_chat(self, height, width):
        self.height = height
        self.width = width
        screen_height = self.winfo_screenheight()
        x1, y0, y1 = self.width, screen_height, screen_height - self.height
        self.canvas.create_rectangle(0, y0, x1, y1, fill="white", outline="white")

    def _draw_right(self):
        screen_width, screen_height = self.winfo_screenwidth(), self.winfo_screenheight()
        x1 = screen_width * 0.5

        self.canvas.create_rectangle(0, 0, x1, screen_height, fill="white", outline="white")

    def _draw_left(self):
        screen_width, screen_height = self.winfo_screenwidth(), self.winfo_screenheight()
        x0 = screen_width * 0.5

        self.canvas.create_rectangle(x0, 0, screen_width, screen_height, fill="white", outline="white")

    def run(self):
        self.mainloop()

class Configuration(tk.Tk):
    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)

        screen_width, screen_height = self.winfo_screenwidth(), self.winfo_screenheight()
        self.center_x, self.center_y = screen_width // 2, screen_height // 2

        # Hotkeys
        self.hotkey = tk.StringVar(value="F5")
        self.enter = tk.StringVar(value="Return")
        self.back = tk.StringVar(value="[")
        self.forth = tk.StringVar(value="]")
        self.mouse_listener = mouse.Listener(on_click=self.on_mouse_click)
        self.mouse_listener.start()

        keyboard.add_hotkey(self.hotkey.get(), self.on_hotkey_pressed)
        keyboard.add_hotkey(self.enter.get(), self.on_enter_pressed)
        keyboard.add_hotkey(self.back.get(), self.on_chat_pressed)
        keyboard.add_hotkey(self.forth.get(), self.on_chat_pressed)

        # Config values
        self.percent = tk.IntVar(value=20)
        self.height = tk.IntVar(value=330) #330 -350  || 480 - 500
        self.width = tk.IntVar(value=520)  #520 - 550 || 570 - 610
        self.height_display = tk.IntVar(value=350)
        self.width_display = tk.IntVar(value=550)
        self.height_display.trace_add("write", self.update_internal_height)
        self.width_display.trace_add("write", self.update_internal_width)
        self.position_x = tk.IntVar(value=self.center_x)
        self.position_y = tk.IntVar(value=self.center_y)
        self.position_str = tk.StringVar(value=f"{self.center_x},{self.center_y}")

        # Overlay control
        self.overlay = None
        self.show_hp_bar = False
        self.show_chat = False
        self.chat_state = "closed"
        self.chat_typed = False
        self.chat_timer = None
        self.chat_length = 0
        self.chat_message = ""
        self.eye = tk.StringVar(value="Both")

        keyboard.hook(self.on_any_key)

        self._set_window_attrs()
        self._create_widgets()

    def _set_window_attrs(self):
        self.title("Configuration")
        self.geometry(f"340x190+{self.center_x - 200}+{self.center_y - 100}")
        self.protocol("WM_DELETE_WINDOW", self.on_close)

    def _create_widgets(self):
        # Layout grid
        for col in range(4):
            self.grid_columnconfigure(col, weight=0)
        for row in range(3):
            self.grid_rowconfigure(row, weight=0)

        # Row 0
        key_frame = tk.Frame(self)
        key_frame.grid(row=0, column=0, sticky="nsew", padx=5)
        tk.Label(key_frame, textvariable=self.hotkey, font=("Arial", 12), relief="groove", wraplength=50, width=4).pack(side="top")
        tk.Button(key_frame, text="Change Hotkey", command=self.on_set_hotkey, font=("Arial", 8), wraplength=50).pack(side="top")
        tk.Button(self, text="Center Location", command=self.on_center, wraplength=50).grid(row=0, column=1, sticky="nsew", padx=5)
        tk.Button(self, text="Pick Location", command=self.on_pick, wraplength=50, padx=0, pady=0).grid(row=0, column=2, sticky="nsew", padx=5)
        tk.Button(self, text="Toggle health bar visibility", command=self.on_hp_bar, wraplength=60).grid(row=0, column=3, sticky="nsew", padx=5)

        # Row 1
        one_eye_frame = tk.Frame(self)
        one_eye_frame.grid(row=1, column=3,sticky="nsew", padx=5, pady=5)
        tk.Button(one_eye_frame, textvariable=self.eye, command=self.on_eye, width=10).pack(side="top")
        tk.Label(one_eye_frame, text="Press to switch blind eye", relief="groove", wraplength=100, font=("Arial", 8)).pack(side="top")

        percent_frame = tk.Frame(self); percent_frame.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
        chat_frame = tk.Frame(self); chat_frame.grid(row=1, column=2, sticky="nsew", padx=5, pady=5)
        chat_height_frame = tk.Frame(chat_frame); chat_height_frame.pack(side="left")
        chat_width_frame = tk.Frame(chat_frame); chat_width_frame.pack(side="left")

        tk.Button(percent_frame, text="<", command=self.on_minus).grid(row=0, column=0)
        self.value_entry = ttk.Entry(percent_frame, textvariable=self.percent, width=6)
        self.value_entry.grid(row=0, column=1)
        tk.Button(percent_frame, text=">", command=self.on_plus).grid(row=0, column=2)
        tk.Label(percent_frame, text="visible area %", relief="groove").grid(row=1, column=0, columnspan=3)

        tk.Label(self, text="Chat box", wraplength=50, relief="groove").grid(row=1, column=1)

        vcmd_height = self.register(lambda P: self.validate(P, 350, 500))
        vcmd_width = self.register(lambda P: self.validate(P, 550, 610))

        tk.Entry(chat_height_frame, textvariable=self.height_display, validatecommand=vcmd_height, width=6).grid(row=0, column=0)
        tk.Label(chat_height_frame, text="height", relief="groove").grid(row=1, column=0)

        tk.Entry(chat_width_frame, textvariable=self.width_display, validatecommand=vcmd_width, width=5).grid(row=0, column=0)
        tk.Label(chat_width_frame, text="width", relief="groove").grid(row=1, column=0)

        # Bottom frame
        bottom_frame = tk.Frame(self)
        bottom_frame.grid(row=2, column=0, columnspan=4, pady=20)
        tk.Button(bottom_frame, text="On", command=self.on_on).pack(side="left", padx=5)
        tk.Button(bottom_frame, text="Off", command=self.on_off).pack(side="left", padx=5)
        tk.Button(bottom_frame, text="Close program", command=self.on_close).pack(side="left", padx=5)

        # Entry validation
        def disable_entry(event):
            try:
                self.percent.set(int(self.value_entry.get()))
            except ValueError:
                pass
            self.focus()
        self.value_entry.bind("<Return>", disable_entry)

    # ===== Event Handlers =====
    def map_display_to_internal(self, display_val, display_ranges, internal_ranges):
        """
        Map a user-facing display value into the internal program value.

        display_val : int -> value entered by the user
        display_ranges : list of tuples [(min1, max1), (min2, max2)]
        internal_ranges : list of tuples [(int_min1, int_max1), (int_min2, int_max2)]

        Returns the corresponding internal value (clamped to internal range)
        """
        for (d_min, d_max), (i_min, i_max) in zip(display_ranges, internal_ranges):
            if d_min <= display_val <= d_max:
                # Linear mapping within this segment
                return int(i_min + (display_val - d_min) * (i_max - i_min) / (d_max - d_min))

        # Outside ranges: clamp to closest internal min/max
        if display_val < display_ranges[0][0]:
            return internal_ranges[0][0]
        if display_val > display_ranges[-1][1]:
            return internal_ranges[-1][1]
        return display_val  # fallback

    def update_internal_height(self, *args):
        try:
            val = self.height_display.get()
            self.height.set(
                self.map_display_to_internal(val, [(350, 500)], [(330, 480)])
            )
        except tk.TclError:
            pass  # ignore empty or invalid input

    def update_internal_width(self, *args):
        try:
            val = self.width_display.get()
            self.width.set(
                self.map_display_to_internal(val, [(550, 610)], [(520, 570)])
            )
        except tk.TclError:
            pass

    def validate(self, P, min_value, max_value):
        if P == "":
            return True
        try:
            value = int(P)
            return min_value <= value <= max_value
        except ValueError:
            return False

    def on_eye(self):
        # Cycle Left → Right → Both → Left ...
        current = self.eye.get()
        if current == "Left":
            self.eye.set("Right")
        elif current == "Right":
            self.eye.set("Both")
        else:
            self.eye.set("Left")

        # Redraw overlay based on the new state
        if self.overlay and self.overlay.winfo_exists():
            self.overlay._redraw()

    def on_mouse_click(self, x, y, button, pressed):
        if pressed and self.chat_state == "typing":
            self.chat_state = "open"
            self.restart_chat_timer(duration=2500)

    def config_has_focus(self):
        # Get the handle of the foreground window
        foreground_hwnd = ctypes.windll.user32.GetForegroundWindow()
        # Get the handle of the config window
        config_hwnd = self.winfo_id()
        return foreground_hwnd == config_hwnd

    def on_chat_pressed(self):
        if self.show_chat:
            if self.chat_timer:
                self.after_cancel(self.chat_timer)
            self.chat_timer = self.after(5000, self.hide_chat)
            return

        self.show_chat = True
        if self.overlay and self.overlay.winfo_exists():
            self.overlay.update_chat_visibility(True, self.height.get(), self.width.get())

        if self.chat_timer:
            self.after_cancel(self.chat_timer)
        self.chat_timer = self.after(5000, self.hide_chat)

    def on_enter_pressed(self):
        if self.config_has_focus() or not (self.overlay and self.overlay.winfo_exists()):
            return

        if self.chat_state == "closed":
            # 1st Enter → open chat
            self.chat_state = "open"
            self.show_chat = True
            self.chat_typed = False
            self.overlay.update_chat_visibility(True, self.height.get(), self.width.get())
            self.restart_chat_timer()  # start 5-second timer for open phase

        elif self.chat_state == "open":
            # 2nd Enter → typing
            self.chat_state = "typing"
            self.chat_typed = False
            # Cancel previous timer; typing phase ignores automatic hide
            if self.chat_timer:
                self.after_cancel(self.chat_timer)
                self.chat_timer = None

        elif self.chat_state == "typing":
            if self.chat_timer:
                self.after_cancel(self.chat_timer)
                self.chat_timer = None
                self.chat_state = "typing"
            elif self.chat_typed:
                self.restart_chat_timer()  # content exists → 5-second timer
                self.chat_message = ""
                self.chat_length = 0
                self.chat_typed = False

            else:
                self.hide_chat()  # nothing typed → close instantly

    def on_any_key(self, event):
        if self.config_has_focus() or event.event_type != "down" or event.name == "enter":
            return

        # Only process key down events for typing
        if self.chat_state not in ("open", "typing"):
            return

        # Handle Tab/Esc to exit typing
        if self.chat_state == "typing" and event.name in ("tab", "esc"):
            self.chat_state = "open"
            self.restart_chat_timer(duration=2500)
            return

        # Handle backspace
        if event.name == "backspace":
            if keyboard.is_pressed("ctrl"):
                self.handle_ctrl_backspace()
            else:
                self.chat_message = self.chat_message[:-1]  # delete last char
                self.chat_length = len(self.chat_message)
            self.chat_typed = self.chat_length > 0
            print(f"[DEBUG] {self.chat_message}")
            return

        # Handle regular letters and special chars
        if len(event.name) == 1 or event.name == "space":
            if event.name == "space":
                self.chat_message += " "  # preserve spaces exactly
            elif len(event.name) == 1:
                if event.name.isalpha():
                    self.chat_message += "x"  # letters → x
                else:
                    self.chat_message += event.name  # special chars stay
            self.chat_length = len(self.chat_message)
            self.chat_typed = self.chat_length > 0
            print(f"[DEBUG] {self.chat_message}")

    def handle_ctrl_backspace(self):
        s = self.chat_message
        if not s:
            return

        i = len(s) - 1

        # Step 1: Delete trailing spaces at the end first
        while i >= 0 and s[i] == ' ':
            i -= 1

        if i < 0:
            # The string was only spaces
            self.chat_message = ""
            self.chat_length = 0
            self.chat_typed = False
            print(f"[DEBUG] Ctrl+Backspace -> {self.chat_message}")
            return

        # Step 2: Delete the last "word"
        while i >= 0:
            if s[i].isalnum():
                i -= 1
            elif s[i] != ' ':
                # Count consecutive special chars before this index
                count = 0
                while i - count >= 0 and not s[i - count].isalnum() and s[i - count] != ' ':
                    count += 1

                if count == 1:
                    # Single connecting special char → check if between letters
                    left_ok = (i - 1 >= 0 and s[i - 1].isalnum())
                    right_ok = (i + 1 < len(s) and s[i + 1].isalnum())
                    if left_ok and right_ok:
                        i -= 1  # Treat as part of the word
                        continue
                    else:
                        i -= 1  # single special char not connecting → delete it
                        break
                else:
                    # Multiple consecutive specials → delete one at a time
                    i -= 1
                    break
            else:
                break

        # Keep everything up to i + 1
        self.chat_message = s[:i + 1]
        self.chat_length = len(self.chat_message)
        self.chat_typed = self.chat_length > 0
        print(f"[DEBUG] Ctrl+Backspace -> {self.chat_message}")

    def restart_chat_timer(self, duration=5000):
        """Cancel previous timer and start a new hide timer in milliseconds."""
        if self.chat_timer:
            try:
                self.after_cancel(self.chat_timer)
            except Exception:
                pass
        self.chat_timer = self.after(duration, self.hide_chat)

    def hide_chat(self):
        self.show_chat = False
        self.chat_state = "closed"
        self.chat_typed = False
        self.chat_length = 0
        if self.overlay and self.overlay.winfo_exists():
            self.overlay.update_chat_visibility(False, self.height.get(), self.width.get())
        self.chat_timer = None

    def on_hp_bar(self):
        self.show_hp_bar = not self.show_hp_bar
        if self.overlay and self.overlay.winfo_exists():
            self.overlay.update_hp_visibility(self.show_hp_bar)

    def on_close(self):
        self.destroy()

    def on_on(self):
        if not (self.overlay and self.overlay.winfo_exists()):
            self.overlay = Overlay(master=self, percent=self.percent.get(),
                                   show_hp_bar=self.show_hp_bar, show_chat=self.show_chat,
                                   height=self.height.get(), width=self.width.get())

    def on_off(self):
        if self.overlay and self.overlay.winfo_exists():
            self.overlay.destroy()
            self.overlay = None

            # Reset chat-related variables
        self.show_chat = False
        self.chat_state = "closed"
        self.chat_typed = False
        self.chat_length = 0
        self.chat_message = ""

        # Cancel any running chat timer
        if self.chat_timer:
            try:
                self.after_cancel(self.chat_timer)
            except Exception:
                pass
            self.chat_timer = None

    def on_minus(self):
        self.percent.set(self.percent.get() - 1)

    def on_plus(self):
        self.percent.set(self.percent.get() + 1)

    def on_center(self):
        pass  # TODO: Implement "center vs follow mouse" toggle

    def on_pick(self):
        pass  # TODO: Implement manual location picking

    def on_set_hotkey(self):
        print("Press a key to set the new hotkey...")
        self.setting_hotkey = True
        self.wait_for_hotkey()

    def wait_for_hotkey(self):
        key = keyboard.read_event(suppress=True)
        if key.event_type == 'down':
            try:
                keyboard.remove_hotkey(self.hotkey.get())
            except KeyError:
                pass
            self.hotkey.set(key.name)
            keyboard.add_hotkey(key.name, self.on_hotkey_pressed)
            print(f"Hotkey updated to: {key.name}")
            self.setting_hotkey = False

    def update_hotkey(self, new_key):
        try:
            keyboard.remove_hotkey(self.hotkey.get())
        except KeyError:
            pass
        self.hotkey.set(new_key)
        keyboard.add_hotkey(new_key, self.on_hotkey_pressed)

    def on_hotkey_pressed(self, event=None):
        if not (self.overlay and self.overlay.winfo_exists()):
            self.on_on()
        else:
            self.on_off()

    def run(self):
        self.mainloop()


if __name__ == "__main__":
    Configuration().run()



