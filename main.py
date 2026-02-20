import tkinter as tk
from tkinter import filedialog, messagebox


class TextEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Text Editor - Portfolio")
        self.root.geometry("900x600")

        self.current_file = None

        self.create_text_area()
        self.create_menu()

    def create_text_area(self):
        self.text_area = tk.Text(
            self.root,
            font=("Consolas", 12),
            undo=True,
            wrap="word"
        )
        self.text_area.pack(fill="both", expand=True)

    def create_menu(self):
        menu_bar = tk.Menu(self.root)
        self.root.config(menu=menu_bar)

        file_menu = tk.Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="Archivo", menu=file_menu)

        file_menu.add_command(label="Nuevo", command=self.new_file)
        file_menu.add_command(label="Abrir", command=self.open_file)
        file_menu.add_command(label="Guardar", command=self.save_file)
        file_menu.add_separator()
        file_menu.add_command(label="Salir", command=self.root.quit)

    def new_file(self):
        self.text_area.delete(1.0, tk.END)
        self.current_file = None
        self.root.title("Nuevo Archivo - Python Text Editor")

    def open_file(self):
        file = filedialog.askopenfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )

        if file:
            self.current_file = file
            self.text_area.delete(1.0, tk.END)

            try:
                with open(file, "r", encoding="utf-8") as f:
                    self.text_area.insert(1.0, f.read())
                self.root.title(f"{file} - Python Text Editor")
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def save_file(self):
        if self.current_file:
            try:
                content = self.text_area.get(1.0, tk.END)
                with open(self.current_file, "w", encoding="utf-8") as f:
                    f.write(content)
                messagebox.showinfo("Guardado", "Archivo guardado correctamente.")
            except Exception as e:
                messagebox.showerror("Error", str(e))
        else:
            file = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
            )

            if file:
                self.current_file = file
                self.save_file()


if __name__ == "__main__":
    root = tk.Tk()
    app = TextEditor(root)
    root.mainloop()