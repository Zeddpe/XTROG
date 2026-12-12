import tkinter as tk
from tkinter import ttk


def main():
    root = tk.Tk()
    root.title("XTROG")
    root.geometry("900x600")
    root.minsize(640, 420)
    root.configure(bg="#10131a")

    style = ttk.Style()
    style.theme_use("clam")
    style.configure(
        "XTROG.TLabel",
        background="#10131a",
        foreground="#f2f4f8",
        font=("Segoe UI", 28, "bold"),
    )
    style.configure(
        "Subtitle.TLabel",
        background="#10131a",
        foreground="#9aa4b2",
        font=("Segoe UI", 11),
    )

    container = tk.Frame(root, bg="#10131a")
    container.pack(expand=True, fill="both")

    ttk.Label(container, text="XTROG", style="XTROG.TLabel").pack(pady=(150, 8))
    ttk.Label(
        container,
        text="Seu aplicativo está pronto para ganhar forma.",
        style="Subtitle.TLabel",
    ).pack()

    root.mainloop()


if __name__ == "__main__":
    main()
