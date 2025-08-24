import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
from .image_loader import list_images_in_folder
from .effects import apply_effect

class ViewerUI(ttk.Frame):
    def __init__(self, master, controller):
        super().__init__(master, padding=8)
        self.controller = controller

        # Toolbar
        toolbar = ttk.Frame(self)
        btn_open = ttk.Button(toolbar, text="📂 Abrir carpeta (O)", command=self.controller.open_folder)
        btn_prev = ttk.Button(toolbar, text="⬅️ Anterior (←)", command=self.controller.prev_image)
        btn_next = ttk.Button(toolbar, text="➡️ Siguiente (→)", command=self.controller.next_image)
        btn_zoom_in = ttk.Button(toolbar, text="➕ Zoom + (+)", command=self.controller.zoom_in)
        btn_zoom_out = ttk.Button(toolbar, text="➖ Zoom - (-)", command=self.controller.zoom_out)
        btn_zoom_reset = ttk.Button(toolbar, text="🔁 Reset", command=self.controller.zoom_reset)
        btn_rot_l = ttk.Button(toolbar, text="↩️ Rotar L (L)", command=lambda: self.controller.rotate(-90))
        btn_rot_r = ttk.Button(toolbar, text="↪️ Rotar R (R)", command=lambda: self.controller.rotate(90))
        self.fit_var = tk.BooleanVar(value=True)
        chk_fit = ttk.Checkbutton(toolbar, text="Ajustar a ventana (F)", variable=self.fit_var, command=self.controller.toggle_fit)
        self.effect_var = tk.StringVar(value='none')
        cmb_effect = ttk.Combobox(toolbar, textvariable=self.effect_var, values=['none','grayscale','sepia','invert'], state="readonly", width=12)
        cmb_effect.bind('<<ComboboxSelected>>', lambda e: self.controller.set_effect(self.effect_var.get()))

        toolbar.grid(column=0, row=0, sticky="ew", pady=(0,8))
        for w in [btn_open, btn_prev, btn_next, btn_zoom_in, btn_zoom_out, btn_zoom_reset, btn_rot_l, btn_rot_r, chk_fit, cmb_effect]:
            w.pack(side=tk.LEFT, padx=4)

        # Canvas area
        self.canvas = tk.Canvas(self, background="#111")
        self.canvas.grid(column=0, row=1, sticky="nsew")

        # Status bar
        self.status = ttk.Label(self, text="Listo")
        self.status.grid(column=0, row=2, sticky="ew", pady=(8,0))

        # Grid config responsive
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Store image for Tk
        self._tk_img = None

        # Bind resize to redraw
        self.canvas.bind("<Configure>", lambda e: self.controller.redraw())

    def render_image(self, pil_img, filename: str, index: int, total: int, zoom: float):
        # Optionally fit to canvas
        c_w = self.canvas.winfo_width()
        c_h = self.canvas.winfo_height()
        img = pil_img

        if self.controller.fit_to_window and c_w > 10 and c_h > 10:
            # scale to fit keeping aspect
            w, h = img.size
            scale = min(c_w / w, c_h / h)
            img = img.resize((max(1, int(w*scale)), max(1, int(h*scale))), Image.LANCZOS)

        if zoom != 1.0:
            w, h = img.size
            img = img.resize((max(1,int(w*zoom)), max(1,int(h*zoom))), Image.LANCZOS)

        self._tk_img = ImageTk.PhotoImage(img)
        self.canvas.delete("all")
        x = (self.canvas.winfo_width() - self._tk_img.width()) // 2
        y = (self.canvas.winfo_height() - self._tk_img.height()) // 2
        self.canvas.create_image(x, y, anchor="nw", image=self._tk_img)
        self.status.config(text=f"{index+1}/{total}  |  {filename}  |  zoom: {zoom:.2f}x  |  fit: {self.controller.fit_to_window}  |  efecto: {self.controller.effect}")