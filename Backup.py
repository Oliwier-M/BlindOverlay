# Simple overlay to simulate blindness in Path of Titans game. Offers three modes: blind on right/left/both eyes. Shows chat when typing, can toggle hp bar visibility.

#VER5
# import tkinter as tk
# from tkinter import ttk
# import keyboard
# import ctypes
#
#
# class Overlay(tk.Toplevel):
#     def __init__(self, master=None, percent=None, show_hp_bar=False, show_chat=False, height=None, width=None):
#         super().__init__(master)
#         self.percent = percent
#         self.height = height
#         self.width = width
#         self.show_hp_bar = show_hp_bar
#         self.show_chat = show_chat
#
#         self._set_window_attrs()
#         self.canvas = tk.Canvas(self, highlightthickness=0, bg="black")
#         self.canvas.pack(fill="both", expand=True)
#
#         self.after(50, self._redraw)
#         self.after(50, self._make_clickthrough)
#
#     def _redraw(self):
#         self.canvas.delete("all")
#         self._draw_circle()
#         if self.show_hp_bar:
#             self._draw_rectangle()
#         if self.show_chat:
#             self._draw_chat()
#
#     def update_hp_visibility(self, show_hp_bar):
#         self.show_hp_bar = show_hp_bar
#         self._redraw()
#
#     def update_chat_visibility(self, show_chat, height=None, width=None):
#         self.show_chat = show_chat
#         self.height = height or self.height
#         self.width = width or self.width
#         self._redraw()
#
#     def _set_window_attrs(self):
#         self.title("Overlay")
#         screen_width = self.winfo_screenwidth()
#         screen_height = self.winfo_screenheight()
#         self.geometry(f"{screen_width}x{screen_height}+0+0")
#         self.update_idletasks()
#         self.config(cursor="none", bg="black")
#         self.focus_force()
#         self.wm_attributes("-topmost", True)
#         self.overrideredirect(True)
#         self.wm_attributes("-transparentcolor", "white")
#
#     def _make_clickthrough(self):
#         try:
#             hwnd = ctypes.windll.user32.GetParent(self.winfo_id())
#             styles = ctypes.windll.user32.GetWindowLongW(hwnd, -20)
#             styles |= 0x80000 | 0x20
#             ctypes.windll.user32.SetWindowLongW(hwnd, -20, styles)
#         except Exception as e:
#             print("Clickthrough not supported on this OS:", e)
#
#     def _draw_circle(self):
#         w = self.winfo_width() or 400
#         h = self.winfo_height() or 400
#         diameter = w * self.percent / 100
#         x0, y0 = (w - diameter) / 2, (h - diameter) / 2
#         x1, y1 = x0 + diameter, y0 + diameter
#
#         self.canvas.create_oval(x0, y0, x1, y1, fill="white", outline="white")
#
#     def _draw_rectangle(self):
#         screen_width, screen_height = self.winfo_screenwidth(), self.winfo_screenheight()
#         w, h = screen_width * 0.37, screen_height * 0.1
#         x0 = (screen_width - w) / 2
#         x1 = x0 + w * 0.95
#         y0, y1 = screen_height - h, screen_height - h / 3
#
#         self.canvas.create_rectangle(x0, y0, x1, y1, fill="white", outline="white")
#
#     def _draw_chat(self):
#         screen_height = self.winfo_screenheight()
#         x1, y0, y1 = self.width, screen_height, screen_height - self.height
#         self.canvas.create_rectangle(0, y0, x1, y1, fill="white", outline="white")
#
#     def run(self):
#         self.mainloop()
#
#
# class Configuration(tk.Tk):
#     def __init__(self, *a, **kw):
#         super().__init__(*a, **kw)
#
#         screen_width, screen_height = self.winfo_screenwidth(), self.winfo_screenheight()
#         self.center_x, self.center_y = screen_width // 2, screen_height // 2
#
#         # Hotkeys
#         self.hotkey = tk.StringVar(value="F5")
#         self.enter = tk.StringVar(value="Return")
#         self.back = tk.StringVar(value="[")
#         self.forth = tk.StringVar(value="]")
#
#         keyboard.add_hotkey(self.hotkey.get(), self.on_hotkey_pressed)
#         keyboard.add_hotkey(self.enter.get(), self.on_enter_pressed)
#         keyboard.add_hotkey(self.back.get(), self.on_chat_pressed)
#         keyboard.add_hotkey(self.forth.get(), self.on_chat_pressed)
#
#         # Config values
#         self.percent = tk.IntVar(value=50)
#         self.height = tk.IntVar(value=330)
#         self.width = tk.IntVar(value=520)
#         self.position_x = tk.IntVar(value=self.center_x)
#         self.position_y = tk.IntVar(value=self.center_y)
#         self.position_str = tk.StringVar(value=f"{self.center_x},{self.center_y}")
#
#         # Overlay control
#         self.overlay = None
#         self.show_hp_bar = False
#         self.show_chat = False
#         self.chat_state = "closed"
#         self.chat_typed = False
#         self.chat_timer = None
#         self.chat_length = 0
#
#         keyboard.hook(self.on_any_key)
#
#         self._set_window_attrs()
#         self._create_widgets()
#
#     def _set_window_attrs(self):
#         self.title("Configuration")
#         self.geometry(f"400x200+{self.center_x - 200}+{self.center_y - 100}")
#         self.protocol("WM_DELETE_WINDOW", self.on_close)
#
#     def _create_widgets(self):
#         # Layout grid
#         for col in range(4):
#             self.grid_columnconfigure(col, weight=0)
#         for row in range(5):
#             self.grid_rowconfigure(row, weight=1)
#
#         # Row 0
#         tk.Label(self, textvariable=self.hotkey, relief="groove").grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
#         tk.Button(self, text="Center Location", command=self.on_center).grid(row=0, column=1, sticky="nsew", padx=5, pady=5)
#         tk.Button(self, text="Pick Location", command=self.on_pick).grid(row=0, column=2, sticky="nsew", padx=5, pady=5)
#
#         frame2 = tk.Frame(self)
#         frame2.grid(row=0, column=3, rowspan=2, sticky="nsew", padx=5, pady=5)
#         tk.Button(frame2, text="Toggle health bar visibility", command=self.on_hp_bar, wraplength=80).pack(side="top")
#
#         # Row 1
#         tk.Button(self, text="Change Hotkey", command=self.on_set_hotkey).grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
#         tk.Label(self, text="Current position", relief="groove").grid(row=1, column=1, sticky="nsew", padx=5, pady=5)
#         tk.Label(self, textvariable=self.position_str, relief="groove").grid(row=1, column=2, sticky="nsew", padx=5, pady=5)
#
#         # Row 2 (Percent + Chat dimensions)
#         percent_frame = tk.Frame(self); percent_frame.grid(row=2, column=0, sticky="nsew", padx=5, pady=5)
#         chat_height_frame = tk.Frame(self); chat_height_frame.grid(row=2, column=1, sticky="nsew", padx=5, pady=5)
#         chat_width_frame = tk.Frame(self); chat_width_frame.grid(row=2, column=2, sticky="nsew", padx=5, pady=5)
#
#         tk.Button(percent_frame, text="<", command=self.on_minus).grid(row=0, column=0)
#         self.value_entry = ttk.Entry(percent_frame, textvariable=self.percent, width=6)
#         self.value_entry.grid(row=0, column=1)
#         tk.Button(percent_frame, text=">", command=self.on_plus).grid(row=0, column=2)
#         tk.Label(percent_frame, text="visible area %", relief="groove").grid(row=1, column=0, columnspan=3)
#
#         tk.Entry(chat_height_frame, textvariable=self.height, width=8).grid(row=0, column=0)
#         tk.Label(chat_height_frame, text="chat box height", relief="groove").grid(row=1, column=0)
#
#         tk.Entry(chat_width_frame, textvariable=self.width, width=8).grid(row=0, column=0)
#         tk.Label(chat_width_frame, text="chat box width", relief="groove").grid(row=1, column=0)
#
#         # Row 4 (Controls)
#         tk.Button(self, text="On", command=self.on_on).grid(row=4, column=0, sticky="nsew", padx=5, pady=5)
#         tk.Button(self, text="Off", command=self.on_off).grid(row=4, column=1, sticky="nsew", padx=5, pady=5)
#         tk.Button(self, text="Close program", command=self.on_close).grid(row=4, column=2, sticky="nsew", padx=5, pady=5)
#
#         # Entry validation
#         def disable_entry(event):
#             try:
#                 self.percent.set(int(self.value_entry.get()))
#             except ValueError:
#                 pass
#             self.focus()
#         self.value_entry.bind("<Return>", disable_entry)
#
#     # ===== Event Handlers =====
#     def config_has_focus(self):
#         # Get the handle of the foreground window
#         foreground_hwnd = ctypes.windll.user32.GetForegroundWindow()
#         # Get the handle of the config window
#         config_hwnd = self.winfo_id()
#         return foreground_hwnd == config_hwnd
#
#     def on_chat_pressed(self):
#         if self.show_chat:
#             if self.chat_timer:
#                 self.after_cancel(self.chat_timer)
#             self.chat_timer = self.after(5000, self.hide_chat)
#             return
#
#         self.show_chat = True
#         if self.overlay and self.overlay.winfo_exists():
#             self.overlay.update_chat_visibility(True, self.height.get(), self.width.get())
#
#         if self.chat_timer:
#             self.after_cancel(self.chat_timer)
#         self.chat_timer = self.after(5000, self.hide_chat)
#
#     def on_enter_pressed(self):
#         if self.config_has_focus() or not (self.overlay and self.overlay.winfo_exists()):
#             return
#
#         if self.chat_state == "closed":
#             # 1st Enter → open chat
#             self.chat_state = "open"
#             self.show_chat = True
#             self.chat_typed = False
#             self.overlay.update_chat_visibility(True, self.height.get(), self.width.get())
#             self.restart_chat_timer()  # start 5-second timer for open phase
#
#         elif self.chat_state == "open":
#             # 2nd Enter → typing
#             self.chat_state = "typing"
#             self.chat_typed = False
#             # Cancel previous timer; typing phase ignores automatic hide
#             if self.chat_timer:
#                 self.after_cancel(self.chat_timer)
#                 self.chat_timer = None
#
#
#         elif self.chat_state == "typing":
#             if self.chat_typed:
#                 self.restart_chat_timer()  # content exists → 5-second timer
#             else:
#                 self.hide_chat()  # nothing typed → close instantly
#
#     def on_any_key(self, event):
#         if self.config_has_focus() or event.event_type != "down" or event.name == "enter":
#             return
#
#         if self.chat_state in ("open", "typing"):
#             # Increment for normal keys
#             if len(event.name) == 1:
#                 self.chat_length += 1
#             # Decrement for backspace/delete
#             elif event.name in ("backspace", "delete"):
#                 self.chat_length = max(0, self.chat_length - 1)
#
#             # Mark chat_typed True only if something is actually typed
#             self.chat_typed = self.chat_length > 0
#
#             # Only start 5-second timer if typing is finished
#             if self.chat_state == "open" and self.chat_typed:
#                 self.restart_chat_timer()
#
#     def restart_chat_timer(self):
#         """Cancel previous timer and start a new 5-second hide timer."""
#         if self.chat_timer:
#             try:
#                 self.after_cancel(self.chat_timer)
#             except Exception:
#                 pass
#         self.chat_timer = self.after(5000, self.hide_chat)
#
#     def hide_chat(self):
#         self.show_chat = False
#         self.chat_state = "closed"
#         self.chat_typed = False
#         self.chat_length = 0
#         if self.overlay and self.overlay.winfo_exists():
#             self.overlay.update_chat_visibility(False, self.height.get(), self.width.get())
#         self.chat_timer = None
#
#     def on_hp_bar(self):
#         self.show_hp_bar = not self.show_hp_bar
#         if self.overlay and self.overlay.winfo_exists():
#             self.overlay.update_hp_visibility(self.show_hp_bar)
#
#     def on_close(self):
#         self.destroy()
#
#     def on_on(self):
#         if not (self.overlay and self.overlay.winfo_exists()):
#             self.overlay = Overlay(master=self, percent=self.percent.get(),
#                                    show_hp_bar=self.show_hp_bar, show_chat=self.show_chat,
#                                    height=self.height.get(), width=self.width.get())
#
#     def on_off(self):
#         if self.overlay and self.overlay.winfo_exists():
#             self.overlay.destroy()
#             self.overlay = None
#
#     def on_minus(self):
#         self.percent.set(self.percent.get() - 1)
#
#     def on_plus(self):
#         self.percent.set(self.percent.get() + 1)
#
#     def on_center(self):
#         pass  # TODO: Implement "center vs follow mouse" toggle
#
#     def on_pick(self):
#         pass  # TODO: Implement manual location picking
#
#     def on_set_hotkey(self):
#         print("Press a key to set the new hotkey...")
#         self.setting_hotkey = True
#         self.wait_for_hotkey()
#
#     def wait_for_hotkey(self):
#         key = keyboard.read_event(suppress=True)
#         if key.event_type == 'down':
#             try:
#                 keyboard.remove_hotkey(self.hotkey.get())
#             except KeyError:
#                 pass
#             self.hotkey.set(key.name)
#             keyboard.add_hotkey(key.name, self.on_hotkey_pressed)
#             print(f"Hotkey updated to: {key.name}")
#             self.setting_hotkey = False
#
#     def update_hotkey(self, new_key):
#         try:
#             keyboard.remove_hotkey(self.hotkey.get())
#         except KeyError:
#             pass
#         self.hotkey.set(new_key)
#         keyboard.add_hotkey(new_key, self.on_hotkey_pressed)
#
#     def on_hotkey_pressed(self, event=None):
#         if not (self.overlay and self.overlay.winfo_exists()):
#             self.on_on()
#         else:
#             self.on_off()
#
#     def run(self):
#         self.mainloop()
#
#
# if __name__ == "__main__":
#     Configuration().run()


#ver4
# import tkinter as tk
# from tkinter import ttk
# import keyboard
# import ctypes
#
#
# class Overlay(tk.Toplevel):
#     def __init__(self, master=None, percent=None, show_hp_bar=False, show_chat=False, height=None, width=None):
#         super().__init__(master)
#         self.percent = percent
#         self.height = height
#         self.width = width
#         self.show_hp_bar = show_hp_bar
#         self.show_chat = show_chat
#
#         self._set_window_attrs()
#         self.canvas = tk.Canvas(self, highlightthickness=0, bg="black")
#         self.canvas.pack(fill="both", expand=True)
#
#         self.after(50, self._redraw)
#         self.after(50, self._make_clickthrough)
#
#     def _redraw(self):
#         self.canvas.delete("all")
#         self._draw_circle()
#         if self.show_hp_bar:
#             self._draw_rectangle()
#         if self.show_chat:
#             self._draw_chat()
#
#     def update_hp_visibility(self, show_hp_bar):
#         self.show_hp_bar = show_hp_bar
#         self._redraw()
#
#     def update_chat_visibility(self, show_chat, height=None, width=None):
#         self.show_chat = show_chat
#         self.height = height or self.height
#         self.width = width or self.width
#         self._redraw()
#
#     def _set_window_attrs(self):
#         self.title("Overlay")
#         screen_width = self.winfo_screenwidth()
#         screen_height = self.winfo_screenheight()
#         self.geometry(f"{screen_width}x{screen_height}+0+0")
#         self.update_idletasks()
#         self.config(cursor="none", bg="black")
#         self.focus_force()
#         self.wm_attributes("-topmost", True)
#         self.overrideredirect(True)
#         self.wm_attributes("-transparentcolor", "white")
#
#     def _make_clickthrough(self):
#         try:
#             hwnd = ctypes.windll.user32.GetParent(self.winfo_id())
#             styles = ctypes.windll.user32.GetWindowLongW(hwnd, -20)
#             styles |= 0x80000 | 0x20
#             ctypes.windll.user32.SetWindowLongW(hwnd, -20, styles)
#         except Exception as e:
#             print("Clickthrough not supported on this OS:", e)
#
#     def _draw_circle(self):
#         w = self.winfo_width() or 400
#         h = self.winfo_height() or 400
#         diameter = w * self.percent / 100
#         x0, y0 = (w - diameter) / 2, (h - diameter) / 2
#         x1, y1 = x0 + diameter, y0 + diameter
#
#         self.canvas.create_oval(x0, y0, x1, y1, fill="white", outline="white")
#
#     def _draw_rectangle(self):
#         screen_width, screen_height = self.winfo_screenwidth(), self.winfo_screenheight()
#         w, h = screen_width * 0.37, screen_height * 0.1
#         x0 = (screen_width - w) / 2
#         x1 = x0 + w * 0.95
#         y0, y1 = screen_height - h, screen_height - h / 3
#
#         self.canvas.create_rectangle(x0, y0, x1, y1, fill="white", outline="white")
#
#     def _draw_chat(self):
#         screen_height = self.winfo_screenheight()
#         x1, y0, y1 = self.width, screen_height, screen_height - self.height
#         self.canvas.create_rectangle(0, y0, x1, y1, fill="white", outline="white")
#
#     def run(self):
#         self.mainloop()
#
#
# class Configuration(tk.Tk):
#     def __init__(self, *a, **kw):
#         super().__init__(*a, **kw)
#
#         screen_width, screen_height = self.winfo_screenwidth(), self.winfo_screenheight()
#         self.center_x, self.center_y = screen_width // 2, screen_height // 2
#
#         # Hotkeys
#         self.hotkey = tk.StringVar(value="F5")
#         self.enter = tk.StringVar(value="Return")
#         self.back = tk.StringVar(value="[")
#         self.forth = tk.StringVar(value="]")
#
#         keyboard.add_hotkey(self.hotkey.get(), self.on_hotkey_pressed)
#         keyboard.add_hotkey(self.enter.get(), self.on_enter_pressed)
#         keyboard.add_hotkey(self.back.get(), self.on_chat_pressed)
#         keyboard.add_hotkey(self.forth.get(), self.on_chat_pressed)
#
#         # Config values
#         self.percent = tk.IntVar(value=50)
#         self.height = tk.IntVar(value=330)
#         self.width = tk.IntVar(value=520)
#         self.position_x = tk.IntVar(value=self.center_x)
#         self.position_y = tk.IntVar(value=self.center_y)
#         self.position_str = tk.StringVar(value=f"{self.center_x},{self.center_y}")
#
#         # Overlay control
#         self.overlay = None
#         self.show_hp_bar = False
#         self.show_chat = False
#         self.chat_state = "closed"
#         self.chat_typed = False
#         self.chat_timer = None
#         self.chat_length = 0
#
#         keyboard.hook(self.on_any_key)
#
#         self._set_window_attrs()
#         self._create_widgets()
#
#     def _set_window_attrs(self):
#         self.title("Configuration")
#         self.geometry(f"400x200+{self.center_x - 200}+{self.center_y - 100}")
#         self.protocol("WM_DELETE_WINDOW", self.on_close)
#
#     def _create_widgets(self):
#         # Layout grid
#         for col in range(4):
#             self.grid_columnconfigure(col, weight=0)
#         for row in range(5):
#             self.grid_rowconfigure(row, weight=1)
#
#         # Row 0
#         tk.Label(self, textvariable=self.hotkey, relief="groove").grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
#         tk.Button(self, text="Center Location", command=self.on_center).grid(row=0, column=1, sticky="nsew", padx=5, pady=5)
#         tk.Button(self, text="Pick Location", command=self.on_pick).grid(row=0, column=2, sticky="nsew", padx=5, pady=5)
#
#         frame2 = tk.Frame(self)
#         frame2.grid(row=0, column=3, rowspan=2, sticky="nsew", padx=5, pady=5)
#         tk.Button(frame2, text="Toggle health bar visibility", command=self.on_hp_bar, wraplength=80).pack(side="top")
#
#         # Row 1
#         tk.Button(self, text="Change Hotkey", command=self.on_set_hotkey).grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
#         tk.Label(self, text="Current position", relief="groove").grid(row=1, column=1, sticky="nsew", padx=5, pady=5)
#         tk.Label(self, textvariable=self.position_str, relief="groove").grid(row=1, column=2, sticky="nsew", padx=5, pady=5)
#
#         # Row 2 (Percent + Chat dimensions)
#         percent_frame = tk.Frame(self); percent_frame.grid(row=2, column=0, sticky="nsew", padx=5, pady=5)
#         chat_height_frame = tk.Frame(self); chat_height_frame.grid(row=2, column=1, sticky="nsew", padx=5, pady=5)
#         chat_width_frame = tk.Frame(self); chat_width_frame.grid(row=2, column=2, sticky="nsew", padx=5, pady=5)
#
#         tk.Button(percent_frame, text="<", command=self.on_minus).grid(row=0, column=0)
#         self.value_entry = ttk.Entry(percent_frame, textvariable=self.percent, width=6)
#         self.value_entry.grid(row=0, column=1)
#         tk.Button(percent_frame, text=">", command=self.on_plus).grid(row=0, column=2)
#         tk.Label(percent_frame, text="visible area %", relief="groove").grid(row=1, column=0, columnspan=3)
#
#         tk.Entry(chat_height_frame, textvariable=self.height, width=8).grid(row=0, column=0)
#         tk.Label(chat_height_frame, text="chat box height", relief="groove").grid(row=1, column=0)
#
#         tk.Entry(chat_width_frame, textvariable=self.width, width=8).grid(row=0, column=0)
#         tk.Label(chat_width_frame, text="chat box width", relief="groove").grid(row=1, column=0)
#
#         # Row 4 (Controls)
#         tk.Button(self, text="On", command=self.on_on).grid(row=4, column=0, sticky="nsew", padx=5, pady=5)
#         tk.Button(self, text="Off", command=self.on_off).grid(row=4, column=1, sticky="nsew", padx=5, pady=5)
#         tk.Button(self, text="Close program", command=self.on_close).grid(row=4, column=2, sticky="nsew", padx=5, pady=5)
#
#         # Entry validation
#         def disable_entry(event):
#             try:
#                 self.percent.set(int(self.value_entry.get()))
#             except ValueError:
#                 pass
#             self.focus()
#         self.value_entry.bind("<Return>", disable_entry)
#
#     # ===== Event Handlers =====
#     def config_has_focus(self):
#         # Get the handle of the foreground window
#         foreground_hwnd = ctypes.windll.user32.GetForegroundWindow()
#         # Get the handle of the config window
#         config_hwnd = self.winfo_id()
#         return foreground_hwnd == config_hwnd
#
#     def on_chat_pressed(self):
#         if self.show_chat:
#             if self.chat_timer:
#                 self.after_cancel(self.chat_timer)
#             self.chat_timer = self.after(5000, self.hide_chat)
#             return
#
#         self.show_chat = True
#         if self.overlay and self.overlay.winfo_exists():
#             self.overlay.update_chat_visibility(True, self.height.get(), self.width.get())
#
#         if self.chat_timer:
#             self.after_cancel(self.chat_timer)
#         self.chat_timer = self.after(5000, self.hide_chat)
#
#     def on_enter_pressed(self):
#         if self.focus_get() is not None or not (self.overlay and self.overlay.winfo_exists()):
#             return
#
#         if self.chat_state == "closed":
#             # 1st Enter → open chat
#             self.chat_state = "open"
#             self.show_chat = True
#             self.chat_typed = False
#             self.overlay.update_chat_visibility(True, self.height.get(), self.width.get())
#             self.restart_chat_timer()  # start 5-second timer for open phase
#
#         elif self.chat_state == "open":
#             # 2nd Enter → typing
#             self.chat_state = "typing"
#             self.chat_typed = False
#             # Cancel previous timer; typing phase ignores automatic hide
#             if self.chat_timer:
#                 self.after_cancel(self.chat_timer)
#                 self.chat_timer = None
#
#
#         elif self.chat_state == "typing":
#             if self.chat_typed:
#                 self.restart_chat_timer()  # content exists → 5-second timer
#             else:
#                 self.hide_chat()  # nothing typed → close instantly
#
#     def on_any_key(self, event):
#         if self.focus_get() is not None or event.event_type != "down" or event.name == "enter":
#             return
#
#         if self.chat_state in ("open", "typing"):
#             # Increment for normal keys
#             if len(event.name) == 1:
#                 self.chat_length += 1
#             # Decrement for backspace/delete
#             elif event.name in ("backspace", "delete"):
#                 self.chat_length = max(0, self.chat_length - 1)
#
#             # Mark chat_typed True only if something is actually typed
#             self.chat_typed = self.chat_length > 0
#
#             # Only start 5-second timer if typing is finished
#             if self.chat_state == "open" and self.chat_typed:
#                 self.restart_chat_timer()
#
#     def restart_chat_timer(self):
#         """Cancel previous timer and start a new 5-second hide timer."""
#         if self.chat_timer:
#             try:
#                 self.after_cancel(self.chat_timer)
#             except Exception:
#                 pass
#         self.chat_timer = self.after(5000, self.hide_chat)
#
#     def hide_chat(self):
#         self.show_chat = False
#         self.chat_state = "closed"
#         self.chat_typed = False
#         self.chat_length = 0
#         if self.overlay and self.overlay.winfo_exists():
#             self.overlay.update_chat_visibility(False, self.height.get(), self.width.get())
#         self.chat_timer = None
#
#     def on_hp_bar(self):
#         self.show_hp_bar = not self.show_hp_bar
#         if self.overlay and self.overlay.winfo_exists():
#             self.overlay.update_hp_visibility(self.show_hp_bar)
#
#     def on_close(self):
#         self.destroy()
#
#     def on_on(self):
#         if not (self.overlay and self.overlay.winfo_exists()):
#             self.overlay = Overlay(master=self, percent=self.percent.get(),
#                                    show_hp_bar=self.show_hp_bar, show_chat=self.show_chat,
#                                    height=self.height.get(), width=self.width.get())
#
#     def on_off(self):
#         if self.overlay and self.overlay.winfo_exists():
#             self.overlay.destroy()
#             self.overlay = None
#
#     def on_minus(self):
#         self.percent.set(self.percent.get() - 1)
#
#     def on_plus(self):
#         self.percent.set(self.percent.get() + 1)
#
#     def on_center(self):
#         pass  # TODO: Implement "center vs follow mouse" toggle
#
#     def on_pick(self):
#         pass  # TODO: Implement manual location picking
#
#     def on_set_hotkey(self):
#         print("Press a key to set the new hotkey...")
#         self.setting_hotkey = True
#         self.wait_for_hotkey()
#
#     def wait_for_hotkey(self):
#         key = keyboard.read_event(suppress=True)
#         if key.event_type == 'down':
#             try:
#                 keyboard.remove_hotkey(self.hotkey.get())
#             except KeyError:
#                 pass
#             self.hotkey.set(key.name)
#             keyboard.add_hotkey(key.name, self.on_hotkey_pressed)
#             print(f"Hotkey updated to: {key.name}")
#             self.setting_hotkey = False
#
#     def update_hotkey(self, new_key):
#         try:
#             keyboard.remove_hotkey(self.hotkey.get())
#         except KeyError:
#             pass
#         self.hotkey.set(new_key)
#         keyboard.add_hotkey(new_key, self.on_hotkey_pressed)
#
#     def on_hotkey_pressed(self, event=None):
#         if not (self.overlay and self.overlay.winfo_exists()):
#             self.on_on()
#         else:
#             self.on_off()
#
#     def run(self):
#         self.mainloop()
#
#
# if __name__ == "__main__":
#     Configuration().run()


#ver 3
# import tkinter as tk
# from tkinter import ttk
# import keyboard
# import ctypes
#
#
# class Overlay(tk.Toplevel):
#     def __init__(self, master=None, percent=None, show_hp_bar=False, show_chat=False, height=None, width=None):
#         super().__init__(master)
#         self.percent = percent
#         self.height = height
#         self.width = width
#         self.show_hp_bar = show_hp_bar
#         self.show_chat = show_chat
#
#         self._set_window_attrs()
#         self.canvas = tk.Canvas(self, highlightthickness=0, bg="black")
#         self.canvas.pack(fill="both", expand=True)
#
#         self.after(50, self._redraw)
#         self.after(50, self._make_clickthrough)
#
#     def _redraw(self):
#         self.canvas.delete("all")
#         self._draw_circle()
#         if self.show_hp_bar:
#             self._draw_rectangle()
#         if self.show_chat:
#             self._draw_chat()
#
#     def update_hp_visibility(self, show_hp_bar):
#         self.show_hp_bar = show_hp_bar
#         self._redraw()
#
#     def update_chat_visibility(self, show_chat, height=None, width=None):
#         self.show_chat = show_chat
#         self.height = height or self.height
#         self.width = width or self.width
#         self._redraw()
#
#     def _set_window_attrs(self):
#         self.title("Overlay")
#         screen_width = self.winfo_screenwidth()
#         screen_height = self.winfo_screenheight()
#         self.geometry(f"{screen_width}x{screen_height}+0+0")
#         self.update_idletasks()
#         self.config(cursor="none", bg="black")
#         self.focus_force()
#         self.wm_attributes("-topmost", True)
#         self.overrideredirect(True)
#         self.wm_attributes("-transparentcolor", "white")
#
#     def _make_clickthrough(self):
#         try:
#             hwnd = ctypes.windll.user32.GetParent(self.winfo_id())
#             styles = ctypes.windll.user32.GetWindowLongW(hwnd, -20)
#             styles |= 0x80000 | 0x20
#             ctypes.windll.user32.SetWindowLongW(hwnd, -20, styles)
#         except Exception as e:
#             print("Clickthrough not supported on this OS:", e)
#
#     def _draw_circle(self):
#         w = self.winfo_width() or 400
#         h = self.winfo_height() or 400
#         diameter = w * self.percent / 100
#         x0, y0 = (w - diameter) / 2, (h - diameter) / 2
#         x1, y1 = x0 + diameter, y0 + diameter
#
#         self.canvas.create_oval(x0, y0, x1, y1, fill="white", outline="white")
#
#     def _draw_rectangle(self):
#         screen_width, screen_height = self.winfo_screenwidth(), self.winfo_screenheight()
#         w, h = screen_width * 0.37, screen_height * 0.1
#         x0 = (screen_width - w) / 2
#         x1 = x0 + w * 0.95
#         y0, y1 = screen_height - h, screen_height - h / 3
#
#         self.canvas.create_rectangle(x0, y0, x1, y1, fill="white", outline="white")
#
#     def _draw_chat(self):
#         screen_height = self.winfo_screenheight()
#         x1, y0, y1 = self.width, screen_height, screen_height - self.height
#         self.canvas.create_rectangle(0, y0, x1, y1, fill="white", outline="white")
#
#     def run(self):
#         self.mainloop()
#
#
# class Configuration(tk.Tk):
#     def __init__(self, *a, **kw):
#         super().__init__(*a, **kw)
#
#         screen_width, screen_height = self.winfo_screenwidth(), self.winfo_screenheight()
#         self.center_x, self.center_y = screen_width // 2, screen_height // 2
#
#         # Hotkeys
#         self.hotkey = tk.StringVar(value="F5")
#         self.enter = tk.StringVar(value="Return")
#         self.back = tk.StringVar(value="[")
#         self.forth = tk.StringVar(value="]")
#
#         keyboard.add_hotkey(self.hotkey.get(), self.on_hotkey_pressed)
#         keyboard.add_hotkey(self.enter.get(), self.on_enter_pressed)
#         keyboard.add_hotkey(self.back.get(), self.on_chat_pressed)
#         keyboard.add_hotkey(self.forth.get(), self.on_chat_pressed)
#
#         # Config values
#         self.percent = tk.IntVar(value=50)
#         self.height = tk.IntVar(value=330)
#         self.width = tk.IntVar(value=520)
#         self.position_x = tk.IntVar(value=self.center_x)
#         self.position_y = tk.IntVar(value=self.center_y)
#         self.position_str = tk.StringVar(value=f"{self.center_x},{self.center_y}")
#
#         # Overlay control
#         self.overlay = None
#         self.show_hp_bar = False
#         self.show_chat = False
#         self.chat_state = "closed"
#         self.chat_typed = False
#         self.chat_timer = None
#
#         keyboard.hook(self.on_any_key)
#
#         self._set_window_attrs()
#         self._create_widgets()
#
#     def _set_window_attrs(self):
#         self.title("Configuration")
#         self.geometry(f"400x200+{self.center_x - 200}+{self.center_y - 100}")
#         self.protocol("WM_DELETE_WINDOW", self.on_close)
#
#     def _create_widgets(self):
#         # Layout grid
#         for col in range(4):
#             self.grid_columnconfigure(col, weight=0)
#         for row in range(5):
#             self.grid_rowconfigure(row, weight=1)
#
#         # Row 0
#         tk.Label(self, textvariable=self.hotkey, relief="groove").grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
#         tk.Button(self, text="Center Location", command=self.on_center).grid(row=0, column=1, sticky="nsew", padx=5, pady=5)
#         tk.Button(self, text="Pick Location", command=self.on_pick).grid(row=0, column=2, sticky="nsew", padx=5, pady=5)
#
#         frame2 = tk.Frame(self)
#         frame2.grid(row=0, column=3, rowspan=2, sticky="nsew", padx=5, pady=5)
#         tk.Button(frame2, text="Toggle health bar visibility", command=self.on_hp_bar, wraplength=80).pack(side="top")
#
#         # Row 1
#         tk.Button(self, text="Change Hotkey", command=self.on_set_hotkey).grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
#         tk.Label(self, text="Current position", relief="groove").grid(row=1, column=1, sticky="nsew", padx=5, pady=5)
#         tk.Label(self, textvariable=self.position_str, relief="groove").grid(row=1, column=2, sticky="nsew", padx=5, pady=5)
#
#         # Row 2 (Percent + Chat dimensions)
#         percent_frame = tk.Frame(self); percent_frame.grid(row=2, column=0, sticky="nsew", padx=5, pady=5)
#         chat_height_frame = tk.Frame(self); chat_height_frame.grid(row=2, column=1, sticky="nsew", padx=5, pady=5)
#         chat_width_frame = tk.Frame(self); chat_width_frame.grid(row=2, column=2, sticky="nsew", padx=5, pady=5)
#
#         tk.Button(percent_frame, text="<", command=self.on_minus).grid(row=0, column=0)
#         self.value_entry = ttk.Entry(percent_frame, textvariable=self.percent, width=6)
#         self.value_entry.grid(row=0, column=1)
#         tk.Button(percent_frame, text=">", command=self.on_plus).grid(row=0, column=2)
#         tk.Label(percent_frame, text="visible area %", relief="groove").grid(row=1, column=0, columnspan=3)
#
#         tk.Entry(chat_height_frame, textvariable=self.height, width=8).grid(row=0, column=0)
#         tk.Label(chat_height_frame, text="chat box height", relief="groove").grid(row=1, column=0)
#
#         tk.Entry(chat_width_frame, textvariable=self.width, width=8).grid(row=0, column=0)
#         tk.Label(chat_width_frame, text="chat box width", relief="groove").grid(row=1, column=0)
#
#         # Row 4 (Controls)
#         tk.Button(self, text="On", command=self.on_on).grid(row=4, column=0, sticky="nsew", padx=5, pady=5)
#         tk.Button(self, text="Off", command=self.on_off).grid(row=4, column=1, sticky="nsew", padx=5, pady=5)
#         tk.Button(self, text="Close program", command=self.on_close).grid(row=4, column=2, sticky="nsew", padx=5, pady=5)
#
#         # Entry validation
#         def disable_entry(event):
#             try:
#                 self.percent.set(int(self.value_entry.get()))
#             except ValueError:
#                 pass
#             self.focus()
#         self.value_entry.bind("<Return>", disable_entry)
#
#     # ===== Event Handlers =====
#     def on_chat_pressed(self):
#         if self.show_chat:
#             if self.chat_timer:
#                 self.after_cancel(self.chat_timer)
#             self.chat_timer = self.after(5000, self.hide_chat)
#             return
#
#         self.show_chat = True
#         if self.overlay and self.overlay.winfo_exists():
#             self.overlay.update_chat_visibility(True, self.height.get(), self.width.get())
#
#         if self.chat_timer:
#             self.after_cancel(self.chat_timer)
#         self.chat_timer = self.after(5000, self.hide_chat)
#
#     def on_enter_pressed(self):
#         if self.focus_get() is not None or not (self.overlay and self.overlay.winfo_exists()):
#             return
#
#         if self.chat_state == "closed":
#             # 1st Enter → open chat
#             self.chat_state = "open"
#             self.show_chat = True
#             self.chat_typed = False
#             self.overlay.update_chat_visibility(True, self.height.get(), self.width.get())
#             self.restart_chat_timer()  # start 5-second timer for open phase
#
#         elif self.chat_state == "open":
#             # 2nd Enter → typing
#             self.chat_state = "typing"
#             self.chat_typed = False
#             # Cancel previous timer; typing phase ignores automatic hide
#             if self.chat_timer:
#                 self.after_cancel(self.chat_timer)
#                 self.chat_timer = None
#
#         elif self.chat_state == "typing":
#             # 3rd Enter → typing finished
#             if self.chat_typed:
#                 # Other key pressed → start 5-second hide timer now
#                 self.restart_chat_timer()
#             else:
#                 # No other key pressed → close instantly
#                 self.hide_chat()
#
#     def on_any_key(self, event):
#         if self.focus_get() is not None or event.event_type != "down" or event.name == "enter":
#             return
#
#         # Only mark that a key was typed
#         if self.chat_state in ("open", "typing"):
#             self.chat_typed = True
#             # Only start 5-second hide timer if typing has already ended (not during typing)
#             if self.chat_state == "open":
#                 self.restart_chat_timer()
#
#     def restart_chat_timer(self):
#         """Cancel previous timer and start a new 5-second hide timer."""
#         if self.chat_timer:
#             try:
#                 self.after_cancel(self.chat_timer)
#             except Exception:
#                 pass
#         self.chat_timer = self.after(5000, self.hide_chat)
#
#     def hide_chat(self):
#         self.show_chat = False
#         self.chat_state = "closed"
#         self.chat_typed = False
#         if self.overlay and self.overlay.winfo_exists():
#             self.overlay.update_chat_visibility(False, self.height.get(), self.width.get())
#         self.chat_timer = None
#
#     def on_hp_bar(self):
#         self.show_hp_bar = not self.show_hp_bar
#         if self.overlay and self.overlay.winfo_exists():
#             self.overlay.update_hp_visibility(self.show_hp_bar)
#
#     def on_close(self):
#         self.destroy()
#
#     def on_on(self):
#         if not (self.overlay and self.overlay.winfo_exists()):
#             self.overlay = Overlay(master=self, percent=self.percent.get(),
#                                    show_hp_bar=self.show_hp_bar, show_chat=self.show_chat,
#                                    height=self.height.get(), width=self.width.get())
#
#     def on_off(self):
#         if self.overlay and self.overlay.winfo_exists():
#             self.overlay.destroy()
#             self.overlay = None
#
#     def on_minus(self):
#         self.percent.set(self.percent.get() - 1)
#
#     def on_plus(self):
#         self.percent.set(self.percent.get() + 1)
#
#     def on_center(self):
#         pass  # TODO: Implement "center vs follow mouse" toggle
#
#     def on_pick(self):
#         pass  # TODO: Implement manual location picking
#
#     def on_set_hotkey(self):
#         print("Press a key to set the new hotkey...")
#         self.setting_hotkey = True
#         self.wait_for_hotkey()
#
#     def wait_for_hotkey(self):
#         key = keyboard.read_event(suppress=True)
#         if key.event_type == 'down':
#             try:
#                 keyboard.remove_hotkey(self.hotkey.get())
#             except KeyError:
#                 pass
#             self.hotkey.set(key.name)
#             keyboard.add_hotkey(key.name, self.on_hotkey_pressed)
#             print(f"Hotkey updated to: {key.name}")
#             self.setting_hotkey = False
#
#     def update_hotkey(self, new_key):
#         try:
#             keyboard.remove_hotkey(self.hotkey.get())
#         except KeyError:
#             pass
#         self.hotkey.set(new_key)
#         keyboard.add_hotkey(new_key, self.on_hotkey_pressed)
#
#     def on_hotkey_pressed(self, event=None):
#         if not (self.overlay and self.overlay.winfo_exists()):
#             self.on_on()
#         else:
#             self.on_off()
#
#     def run(self):
#         self.mainloop()
#
#
# if __name__ == "__main__":
#     Configuration().run()




#ver 2
# import tkinter as tk
# from tkinter import ttk
# import keyboard
# import ctypes
#
# class Overlay(tk.Toplevel):
#     def __init__(self, master=None, percent=None, show_hp_bar=False, show_chat=False, height=None, width=None):
#         super().__init__(master)
#         self.percent = percent
#         self.height = height
#         self.width = width
#         self._set_window_attrs()
#         self.show_hp_bar = show_hp_bar
#         self.show_chat = show_chat
#         self.canvas = tk.Canvas(self, highlightthickness=0, bg="black")
#         self.canvas.pack(fill="both", expand=True)
#         self.after(50, self._draw_circle)
#
#         # if self.show_hp_bar:
#         #     self.after(50, self._draw_rectangle)
#         #
#         # if self.show_chat:
#         #     self.after(50, self._draw_chat)
#
#         self.after(50, self._make_clickthrough)
#
#     def _redraw(self):
#         self.canvas.delete("all")
#         self._draw_circle()
#         if self.show_hp_bar:
#             self._draw_rectangle()
#         if self.show_chat:
#             self._draw_chat()
#
#     def update_hp_visibility(self, show_hp_bar):
#         self.show_hp_bar = show_hp_bar
#         self._redraw()
#
#     def update_chat_visibility(self, show_chat, height=None, width=None):
#         self.show_chat = show_chat
#         self.height = height or self.height
#         self.width = width or self.width
#         self._redraw()
#
#     def _set_window_attrs(self):
#         self.title("Overlay")
#         screen_width = self.winfo_screenwidth()
#         screen_height = self.winfo_screenheight()
#         self.geometry(f"{screen_width}x{screen_height}+0+0")
#         self.update_idletasks()
#         self.config(cursor="none")
#         self.configure(bg="black")
#         self.focus_force()
#         self.wm_attributes("-topmost", True)
#         self.overrideredirect(True)
#         self.wm_attributes("-transparentcolor", "white")
#
#     def _make_clickthrough(self):
#         try:
#             hwnd = ctypes.windll.user32.GetParent(self.winfo_id())
#             styles = ctypes.windll.user32.GetWindowLongW(hwnd, -20)
#             styles |= 0x80000 | 0x20
#             ctypes.windll.user32.SetWindowLongW(hwnd, -20, styles)
#         except Exception as e:
#             print("Clickthrough not supported on this OS:", e)
#
#     def _draw_circle(self):
#         w = self.winfo_width() or 400
#         h = self.winfo_height() or 400
#         diameter = w * self.percent / 100
#         x0 = (w - diameter) / 2
#         y0 = (h - diameter) / 2
#         x1 = x0 + diameter
#         y1 = y0 + diameter
#
#         self.canvas.delete("all")
#         self.canvas.create_oval(x0, y0, x1, y1, fill="white", outline="white")
#
#     def _draw_rectangle(self):
#         screen_width = self.winfo_screenwidth()
#         screen_height = self.winfo_screenheight()
#         w = screen_width * 37/100
#         h = screen_height * 1/10
#         x0 = (screen_width - w) / 2
#         x1 = x0 + w * 95/100
#         y0 = screen_height - h
#         y1 = screen_height - h / 3
#
#         self.canvas.create_rectangle(x0,y0,x1,y1, fill="white", outline="white")
#
#     def _draw_chat(self):
#         screen_height = self.winfo_screenheight()
#         x1 = self.width
#         y0 = screen_height
#         y1 = screen_height - self.height
#
#         self.canvas.create_rectangle(0, y0, x1, y1, fill="white", outline="white")
#
#         # TODO: add visibility on chat window, if possible make it only visible when chat is active
#
#     def run(self):
#         self.mainloop()
#
# class Configuration(tk.Tk):
#     def __init__(self, *a, **kw):
#         tk.Tk.__init__(self, *a, **kw)
#
#         screen_width = self.winfo_screenwidth()
#         screen_height = self.winfo_screenheight()
#         self.center_x = screen_width // 2
#         self.center_y = screen_height // 2
#
#         self.hotkey = tk.StringVar(value="F5")
#         self.enter = tk.StringVar(value="Return")
#         self.back = tk.StringVar(value="[")
#         self.forth = tk.StringVar(value="]")
#         keyboard.add_hotkey(self.hotkey.get(), self.on_hotkey_pressed)
#         keyboard.add_hotkey(self.enter.get(), self.on_enter_pressed)
#         keyboard.add_hotkey(self.back.get(), self.on_chat_pressed)
#         keyboard.add_hotkey(self.forth.get(), self.on_chat_pressed)
#         self.percent = tk.IntVar(value=50)
#         self.height = tk.IntVar(value=330)
#         self.width = tk.IntVar(value=520)
#         self.position_x = tk.IntVar(value=self.center_x)
#         self.position_y = tk.IntVar(value=self.center_y)
#         self.position_str = tk.StringVar()
#         self.position_str.set(f"{self.position_x.get()},{self.position_y.get()}")
#
#         self._set_window_attrs()
#         self._create_widgets()
#         self.overlay = None
#         self.show_hp_bar = False
#         self.show_chat = False
#         self.chat_state = "closed"
#         self.chat_typed = False
#         keyboard.hook(self.on_any_key)
#         self.chat_timer = None
#
#     def _set_window_attrs(self):
#         self.title("Configuration")
#         self.geometry(f"400x200+{self.center_x - 200}+{self.center_y - 100}")
#         self.protocol("WM_DELETE_WINDOW", self.on_close)
#
#     def _create_widgets(self):
#         self.grid_columnconfigure(0, weight=0)
#         self.grid_columnconfigure(1, weight=0)
#         self.grid_columnconfigure(2, weight=0)
#         self.grid_columnconfigure(3, weight=0)
#         self.grid_rowconfigure(0, weight=2)
#         self.grid_rowconfigure(1, weight=1)
#         self.grid_rowconfigure(2, weight=1)
#
#         percent_frame = tk.Frame(self)
#         percent_frame.grid(row=2, column=0, columnspan=1, sticky="nsew", padx=5, pady=5)
#         chat_height_frame = tk.Frame(self)
#         chat_height_frame.grid(row=2, column=1, columnspan=1, sticky="nsew", padx=5, pady=5)
#         chat_width_frame = tk.Frame(self)
#         chat_width_frame.grid(row=2, column=2, columnspan=1, sticky="nsew", padx=5, pady=5)
#
#         self.grid_rowconfigure(3, weight=2)
#         self.grid_rowconfigure(4, weight=1)
#
# #ROW 0
#         hotkey_label = tk.Label(self, textvariable=self.hotkey, relief="groove")
#         hotkey_label.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
#
#         center_button = tk.Button(self, text="Center Location",command=self.on_center )  # TODO: make text change between Center to Follow mouse based on the mode
#         center_button.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)
#
#         pick_loc_button = tk.Button(self, text="Pick Location", command=self.on_pick, width=10)
#         pick_loc_button.grid(row=0, column=2, sticky="nsew", padx=5, pady=5)
#
#         frame2 = tk.Frame(self)
#         frame2.grid(row=0, column=3, rowspan=2, sticky="nsew", padx=5, pady=5)
#
#         hp_bar_button = tk.Button(frame2, text="Toggle health bar visibility", command=self.on_hp_bar, wraplength=80)
#         hp_bar_button.pack(side="top")
#
# #ROW 1
#         set_hotkey_button = tk.Button(self, text="Change Hotkey", command=self.on_set_hotkey)  # TODO: make text change Set Hotkey to ... when selecting and show text below saying "set hotkey by pressing a key"
#         set_hotkey_button.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
#
#         position_label = tk.Label(self, text="Current position", relief="groove")
#         position_label.grid(row=1, column=1, sticky="nsew", padx=5, pady=5)
#
#         pos_val_label = tk.Label(self, textvariable=self.position_str, relief="groove")
#         pos_val_label.grid(row=1, column=2, sticky="nsew", padx=5, pady=5)
#
# #ROW 2
#         minus_button = tk.Button(percent_frame, text="<", command=self.on_minus)
#         minus_button.grid(row=0, column=0)
#
#         self.value_entry = ttk.Entry(percent_frame, textvariable=self.percent, width=6)
#         self.value_entry.grid(row=0, column=1)
#
#         plus_button = tk.Button(percent_frame, text=">", command=self.on_plus)
#         plus_button.grid(row=0, column=2)
#
#         perc_label = tk.Label(percent_frame, text="visible area %", relief="groove")
#         perc_label.grid(row=1, column=0, columnspan=3)
#
#         chat_height_entry = tk.Entry(chat_height_frame,textvariable=self.height, width=8)
#         chat_height_entry.grid(row=0, column=0)
#
#         chat_h_label = tk.Label(chat_height_frame, text="chat box height", relief="groove")
#         chat_h_label.grid(row=1, column=0)
#
#         chat_width_entry = tk.Entry(chat_width_frame, textvariable=self.width, width=8)
#         chat_width_entry.grid(row=0, column=0)
#
#         chat_w_label = tk.Label(chat_width_frame, text="chat box width", relief="groove")
#         chat_w_label.grid(row=1, column=0)
#
# #ROW 4
#         on_button = tk.Button(self, text="On", command=self.on_on)
#         on_button.grid(row=4, column=0, sticky="nsew", padx=5, pady=5)
#
#         off_button = tk.Button(self, text="Off", command=self.on_off)
#         off_button.grid(row=4, column=1, sticky="nsew", padx=5, pady=5)
#
#         close_button = tk.Button(self, text="Close program", command=self.on_close)
#         close_button.grid(row=4, column=2, sticky="nsew", padx=5, pady=5)
#
#         def disable_entry(event):
#             try:
#                 val = int(self.value_entry.get())
#                 self.percent.set(val)
#             except ValueError:
#                 pass
#             self.focus()
#
#         self.value_entry.bind("<Return>", disable_entry)
#
#     def on_any_key(self, event):
#         if self.chat_state == "typing" and event.event_type == "down":
#             if event.name != "enter":  # ignore Enter itself
#                 self.chat_typed = True
#
#
#     def hide_chat(self):
#         self.show_chat = False
#         self.chat_timer = None
#         self.chat_state = "closed"
#         if self.overlay is not None and self.overlay.winfo_exists():
#             self.overlay.update_chat_visibility(False, self.height.get(), self.width.get())
#
#     # def on_enter_pressed(self):
#     #     print("enter pressed")
#     #     self.show_chat = not self.show_chat
#     #
#     #     if self.overlay is not None and self.overlay.winfo_exists():
#     #         self.overlay.update_chat_visibility(self.show_chat, self.height.get(), self.width.get())
#     #     self.after(5000, self.hide_chat)
#
#     def on_chat_pressed(self):
#         if self.show_chat:  # already visible, ignore
#             # reset the hide timer only
#             if self.chat_timer:
#                 self.after_cancel(self.chat_timer)
#             self.chat_timer = self.after(5000, self.hide_chat)
#             return
#
#         self.show_chat = True
#         if self.overlay is not None and self.overlay.winfo_exists():
#             self.overlay.update_chat_visibility(True, self.height.get(), self.width.get())
#
#         # set timer to hide chat
#         if self.chat_timer:
#             self.after_cancel(self.chat_timer)
#         self.chat_timer = self.after(5000, self.hide_chat)
#
#     def on_enter_pressed(self):
#         if self.overlay is None or not self.overlay.winfo_exists():
#             return  # ignore if overlay is off
#
#         # initialize chat_state if missing
#         if not hasattr(self, "chat_state"):
#             self.chat_state = "closed"
#
#         if self.chat_state == "closed":
#             # 1st Enter → open chat
#             self.chat_state = "open"
#             self.show_chat = True
#             self.overlay.update_chat_visibility(True, self.height.get(), self.width.get())
#
#             if self.chat_timer:
#                 self.after_cancel(self.chat_timer)
#             self.chat_timer = None
#
#         elif self.chat_state == "open":
#             # 2nd Enter → typing mode
#             self.chat_state = "typing"
#
#             if self.chat_timer:
#                 self.after_cancel(self.chat_timer)
#             self.chat_timer = None
#
#         elif self.chat_state == "typing":
#             # 3rd Enter → send message, chat stays for 5s then closes
#             self.chat_state = "closed"
#             if self.chat_timer:
#                 self.after_cancel(self.chat_timer)
#
#             if self.chat_typed:
#                 # message typed → close after 5s
#                 self.chat_timer = self.after(5000, self.hide_chat)
#             else:
#                 # nothing typed → close instantly
#                 self.hide_chat()
#
#     def on_hp_bar(self):
#         self.show_hp_bar = not self.show_hp_bar
#
#         if self.overlay is not None and self.overlay.winfo_exists():
#             self.overlay.update_hp_visibility(self.show_hp_bar)
#
#     def on_close(self):
#         self.destroy()
#
#     def on_on(self):
#         if self.overlay is None or not self.overlay.winfo_exists():
#             self.overlay = Overlay(master=self, percent=self.percent.get(), show_hp_bar=self.show_hp_bar, show_chat=self.show_chat, height=self.height.get(), width=self.width.get())
#
#     def on_off(self):
#         if self.overlay is not None and self.overlay.winfo_exists():
#             self.overlay.destroy()
#             self.overlay = None
#
#     def on_minus(self):
#         print("minus")
#         self.percent.set(self.percent.get() - 1)
#
#     def on_plus(self):
#         print("plus")
#         self.percent.set(self.percent.get() + 1)
#
#     def on_center(self):
#         print("CENTER pressed")
#
#     def on_pick(self):
#         print("PICK LOC pressed")
#
#     def on_set_hotkey(self):
#         print("Press a key to set the new hotkey...")
#         self.setting_hotkey = True
#         self.wait_for_hotkey()
#
#     def wait_for_hotkey(self):
#         key = keyboard.read_event(suppress=True)
#         if key.event_type == 'down':
#             try:
#                 keyboard.remove_hotkey(self.hotkey.get())
#             except KeyError:
#                 pass
#             self.hotkey.set(key.name)
#             keyboard.add_hotkey(key.name, self.on_hotkey_pressed)
#             print(f"Hotkey updated to: {key.name}")
#             self.setting_hotkey = False
#
#     def update_hotkey(self, new_key):
#         try:
#             keyboard.remove_hotkey(self.hotkey.get())
#         except KeyError:
#             pass
#         self.hotkey.set(new_key)
#         keyboard.add_hotkey(new_key, self.on_hotkey_pressed)
#
#     def on_hotkey_pressed(self, event=None):
#         print(f"Hotkey pressed: {self.hotkey.get()}")
#         if self.overlay is None or not self.overlay.winfo_exists():
#             self.on_on()
#         else:
#             self.on_off()
#
#     def run(self):
#         self.mainloop()
#
# if __name__ == "__main__":
#     Configuration().run()


#ver 1
# import tkinter as tk
# from tkinter import ttk
# import keyboard
# import ctypes
#
# class Overlay(tk.Toplevel):
#     def __init__(self, master=None, percent=None, show_hp_bar=False):
#         super().__init__(master)
#         self.percent = percent
#         self._set_window_attrs()
#         self.show_hp_bar = show_hp_bar
#         self.canvas = tk.Canvas(self, highlightthickness=0, bg="black")
#         self.canvas.pack(fill="both", expand=True)
#         self.after(50, self._draw_circle)
#
#         if self.show_hp_bar:
#             self.after(50, self._draw_rectangle)
#
#         self.after(50, self._make_clickthrough)
#
#
#     def _set_window_attrs(self):
#         self.title("Overlay")
#         screen_width = self.winfo_screenwidth()
#         screen_height = self.winfo_screenheight()
#         self.geometry(f"{screen_width}x{screen_height}+0+0")
#         self.update_idletasks()
#         self.config(cursor="none")
#         self.configure(bg="black")
#         self.focus_force()
#         self.wm_attributes("-topmost", True)
#         self.overrideredirect(True)
#         self.wm_attributes("-transparentcolor", "white")
#
#     def _make_clickthrough(self):
#         try:
#             hwnd = ctypes.windll.user32.GetParent(self.winfo_id())
#             styles = ctypes.windll.user32.GetWindowLongW(hwnd, -20)
#             styles |= 0x80000 | 0x20
#             ctypes.windll.user32.SetWindowLongW(hwnd, -20, styles)
#         except Exception as e:
#             print("Clickthrough not supported on this OS:", e)
#
#     def _draw_circle(self):
#         w = self.winfo_width() or 400
#         h = self.winfo_height() or 400
#         diameter = w * self.percent / 100
#         x0 = (w - diameter) / 2
#         y0 = (h - diameter) / 2
#         x1 = x0 + diameter
#         y1 = y0 + diameter
#
#         self.canvas.delete("all")
#         self.canvas.create_oval(x0, y0, x1, y1, fill="white", outline="white")
#
#     def _draw_rectangle(self):
#         screen_width = self.winfo_screenwidth()
#         screen_height = self.winfo_screenheight()
#         w = screen_width * 37/100
#         h = screen_height * 1/10
#         x0 = (screen_width - w) / 2
#         x1 = x0 + w * 95/100
#         y0 = screen_height - h
#         y1 = screen_height - h / 3
#
#         self.canvas.create_rectangle(x0,y0,x1,y1, fill="white", outline="white")
#
#     def run(self):
#         self.mainloop()
#
# class Configuration(tk.Tk):
#     def __init__(self, *a, **kw):
#         tk.Tk.__init__(self, *a, **kw)
#
#         screen_width = self.winfo_screenwidth()
#         screen_height = self.winfo_screenheight()
#         self.center_x = screen_width // 2
#         self.center_y = screen_height // 2
#
#         self.hotkey = tk.StringVar(value="F5")
#         keyboard.add_hotkey(self.hotkey.get(), self.on_hotkey_pressed)
#         self.percent = tk.IntVar(value=50)
#         self.position_x = tk.IntVar(value=self.center_x)
#         self.position_y = tk.IntVar(value=self.center_y)
#         self.position_str = tk.StringVar()
#         self.position_str.set(f"{self.position_x.get()},{self.position_y.get()}")
#
#         self._set_window_attrs()
#         self._create_widgets()
#         self.overlay = None
#         self.show_hp_bar = False
#
#     def _set_window_attrs(self):
#         self.title("Configuration")
#         self.geometry(f"400x200+{self.center_x - 200}+{self.center_y - 100}")
#         self.protocol("WM_DELETE_WINDOW", self.on_close)
#
#     def _create_widgets(self):
#         self.grid_columnconfigure(0, weight=0)
#         self.grid_columnconfigure(1, weight=0)
#         self.grid_columnconfigure(2, weight=0)
#         self.grid_columnconfigure(3, weight=0)
#         self.grid_rowconfigure(0, weight=2)
#         self.grid_rowconfigure(1, weight=1)
#         self.grid_rowconfigure(2, weight=1)
#
#         frame = tk.Frame(self)
#         frame.grid(row=2, column=1, columnspan=2, sticky="nsew", padx=5, pady=5)
#
#         self.grid_rowconfigure(3, weight=1)
#
# #ROW 0
#         hotkey_label = tk.Label(self, textvariable=self.hotkey, relief="groove")
#         hotkey_label.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
#
#         center_button = tk.Button(self, text="Center Location",command=self.on_center)  # TODO: make text change between Center to Follow mouse based on the mode
#         center_button.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)
#
#         pick_loc_button = tk.Button(self, text="Pick Location", command=self.on_pick)
#         pick_loc_button.grid(row=0, column=2, sticky="nsew", padx=5, pady=5)
#
#         frame2 = tk.Frame(self)
#         frame2.grid(row=0, column=3, rowspan=2, sticky="nsew", padx=5, pady=5)
#
#         hp_bar_button = tk.Button(frame2, text="Toggle health bar visibility", command=self.on_hp_bar, wraplength=80)
#         hp_bar_button.pack(side="top")
#
# #ROW 1
#         set_hotkey_button = tk.Button(self, text="Change Hotkey", command=self.on_set_hotkey)  # TODO: make text change Set Hotkey to ... when selecting and show text below saying "set hotkey by pressing a key"
#         set_hotkey_button.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
#
#         position_label = tk.Label(self, text="Current position", relief="groove")
#         position_label.grid(row=1, column=1, sticky="nsew", padx=5, pady=5)
#
#         pos_val_label = tk.Label(self, textvariable=self.position_str, relief="groove")
#         pos_val_label.grid(row=1, column=2, sticky="nsew", padx=5, pady=5)
#
# #ROW 2
#         perc_label = tk.Label(self, text="Visible area %", relief="groove")
#         perc_label.grid(row=2, column=0, sticky="nsew", padx=5, pady=5)
#
#         minus_button = tk.Button(frame, text="<", command=self.on_minus)
#         minus_button.pack(side="left")
#
#         self.value_entry = ttk.Entry(frame, textvariable=self.percent)
#         self.value_entry.pack(side="left")
#
#         plus_button = tk.Button(frame, text=">", command=self.on_plus)
#         plus_button.pack(side="left")
#
# #ROW 3
#         on_button = tk.Button(self, text="On", command=self.on_on)
#         on_button.grid(row=3, column=0, sticky="nsew", padx=5, pady=5)
#
#         off_button = tk.Button(self, text="Off", command=self.on_off)
#         off_button.grid(row=3, column=1, sticky="nsew", padx=5, pady=5)
#
#         close_button = tk.Button(self, text="Close program", command=self.on_close)
#         close_button.grid(row=3, column=2, sticky="nsew", padx=5, pady=5)
#
#         def disable_entry(event):
#             try:
#                 val = int(self.value_entry.get())
#                 self.percent.set(val)
#             except ValueError:
#                 pass
#             self.focus()
#
#         self.value_entry.bind("<Return>", disable_entry)
#
#     def on_hp_bar(self):
#         self.show_hp_bar = not self.show_hp_bar
#
#         if self.overlay is not None and self.overlay.winfo_exists():
#             self.on_off()
#             self.on_on()
#
#     def on_close(self):
#         self.destroy()
#
#     def on_on(self):
#         if self.overlay is None or not self.overlay.winfo_exists():
#             self.overlay = Overlay(master=self, percent=self.percent.get(), show_hp_bar=self.show_hp_bar)
#
#     def on_off(self):
#         if self.overlay is not None and self.overlay.winfo_exists():
#             self.overlay.destroy()
#             self.overlay = None
#
#     def on_minus(self):
#         print("minus")
#         self.percent.set(self.percent.get() - 1)
#
#     def on_plus(self):
#         print("plus")
#         self.percent.set(self.percent.get() + 1)
#
#     def on_center(self):
#         print("CENTER pressed")
#
#     def on_pick(self):
#         print("PICK LOC pressed")
#
#     def on_set_hotkey(self):
#         print("Press a key to set the new hotkey...")
#         self.setting_hotkey = True
#         self.wait_for_hotkey()
#
#     def wait_for_hotkey(self):
#         key = keyboard.read_event(suppress=True)
#         if key.event_type == 'down':
#             try:
#                 keyboard.remove_hotkey(self.hotkey.get())
#             except KeyError:
#                 pass
#             self.hotkey.set(key.name)
#             keyboard.add_hotkey(key.name, self.on_hotkey_pressed)
#             print(f"Hotkey updated to: {key.name}")
#             self.setting_hotkey = False
#
#     def update_hotkey(self, new_key):
#         try:
#             keyboard.remove_hotkey(self.hotkey.get())
#         except KeyError:
#             pass
#         self.hotkey.set(new_key)
#         keyboard.add_hotkey(new_key, self.on_hotkey_pressed)
#
#     def on_hotkey_pressed(self, event=None):
#         print(f"Hotkey pressed: {self.hotkey.get()}")
#         if self.overlay is None or not self.overlay.winfo_exists():
#             self.on_on()
#         else:
#             self.on_off()
#
#     def run(self):
#         self.mainloop()
#
# if __name__ == "__main__":
#     Configuration().run()