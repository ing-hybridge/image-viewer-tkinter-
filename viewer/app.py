import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
from PIL import Image
from .ui import ViewerUI
from .image_loader import list_images_in_folder
from .effects import apply_effect

class ImageViewerApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Tkinter Image Viewer")
        self.root.geometry("1000x700")
        self.root.minsize(640, 480)

        # State
        self.folder = None
        self.images = []
        self.index = -1
        self.zoom = 1.0
        self.fit_to_window = True
        self.rotation = 0  # degrees
        self.effect = 'none'
        self.current_image_cache = None  # PIL.Image original (post-rotation, pre-effect)

        # UI
        self.ui = ViewerUI(self.root, self)
        self.ui.grid(column=0, row=0, sticky="nsew")
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(0, weight=1)

        # Shortcuts
        self.root.bind("<Left>", lambda e: self.prev_image())
        self.root.bind("<Right>", lambda e: self.next_image())
        self.root.bind("+", lambda e: self.zoom_in())
        self.root.bind("-", lambda e: self.zoom_out())
        self.root.bind("r", lambda e: self.rotate(90))
        self.root.bind("l", lambda e: self.rotate(-90))
        self.root.bind("f", lambda e: self.toggle_fit())
        self.root.bind("o", lambda e: self.open_folder())

    # Controller methods
    def run(self):
        self.root.mainloop()

    def open_folder(self):
        folder = filedialog.askdirectory(title="Selecciona una carpeta con imágenes")
        if not folder:
            return
        self.folder = folder
        self.images = list_images_in_folder(folder)
        if not self.images:
            messagebox.showwarning("Sin imágenes", "No se encontraron imágenes compatibles en la carpeta.")
            return
        self.index = 0
        self.zoom = 1.0
        self.rotation = 0
        self.effect = 'none'
        self._load_current_image()
        self.redraw()

    def next_image(self):
        if not self.images:
            return
        self.index = (self.index + 1) % len(self.images)
        self.zoom = 1.0
        self.rotation = 0
        self._load_current_image()
        self.redraw()

    def prev_image(self):
        if not self.images:
            return
        self.index = (self.index - 1) % len(self.images)
        self.zoom = 1.0
        self.rotation = 0
        self._load_current_image()
        self.redraw()

    def zoom_in(self):
        self.zoom *= 1.1
        self.redraw()

    def zoom_out(self):
        self.zoom /= 1.1
        if self.zoom < 0.1:
            self.zoom = 0.1
        self.redraw()

    def zoom_reset(self):
        self.zoom = 1.0
        self.redraw()

    def toggle_fit(self):
        self.fit_to_window = not self.fit_to_window
        self.redraw()

    def rotate(self, degrees: int):
        self.rotation = (self.rotation + degrees) % 360
        self._load_current_image()
        self.redraw()

    def set_effect(self, effect: str):
        self.effect = effect
        self.redraw()

    # Internal helpers
    def _load_current_image(self):
        if not self.images or self.index < 0:
            self.current_image_cache = None
            return
        path = self.images[self.index]
        try:
            img = Image.open(path).convert("RGBA")
            if self.rotation:
                img = img.rotate(self.rotation, expand=True)
            self.current_image_cache = img
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir la imagen:\n{path}\n\n{e}")
            self.current_image_cache = None

    def _processed_image(self):
        if self.current_image_cache is None:
            return None
        img = self.current_image_cache
        # apply effect
        img2 = apply_effect(img.convert('RGB'), self.effect)
        return img2

    def redraw(self):
        if not self.images or self.index < 0:
            self.ui.status.config(text="Sin imagen")
            self.ui.canvas.delete("all")
            return
        img = self._processed_image()
        if img is None:
            return
        filename = str(self.images[self.index].name)
        self.ui.render_image(img, filename, self.index, len(self.images), self.zoom)