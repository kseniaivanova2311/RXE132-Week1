import requests
import tkinter as tk
from PIL import Image, ImageTk
from io import BytesIO


def get_cat_fact():
    response = requests.get("https://catfact.ninja/fact")
    data = response.json()
    return data["fact"]


def get_cat_image():
    response = requests.get("https://cataas.com/cat")
    image = Image.open(BytesIO(response.content))
    image.thumbnail((400, 400))
    return ImageTk.PhotoImage(image)


def update_cat():
    fact = get_cat_fact()
    fact_label.config(text=fact)

    photo = get_cat_image()
    image_label.config(image=photo)
    image_label.image = photo


window = tk.Tk()
window.title("Alexela's Cat Facts")
window.geometry("500x650")

fact_label = tk.Label(
    window,
    text="",
    wraplength=450,
    font=("Arial", 14)
)
fact_label.pack(pady=15)

image_label = tk.Label(window)
image_label.pack(pady=10)

button = tk.Button(
    window,
    text="Get a new cat fact",
    command=update_cat,
    font=("Arial", 14)
)
button.pack(pady=15)

update_cat()

window.mainloop()