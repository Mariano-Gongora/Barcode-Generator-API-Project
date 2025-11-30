import customtkinter as ctk
from PIL import Image, ImageTk
import urllib.request
from io import BytesIO


def GenerateBarcode(text,ImageLabelWidget):
    url="https://barcodeapi.org/api/auto/"+text
    with urllib.request.urlopen(url) as u:
        ImageData=u.read()
    
    Img=Image.open(BytesIO(ImageData))
    
    TkinterPhoto=ImageTk.PhotoImage(Img)
    
    ImageLabelWidget.configure(image=TkinterPhoto)
    ImageLabelWidget.grid(column=0,row=3)

app = ctk.CTk()
app.geometry("800x500")

app.columnconfigure(0,weight=1)

ctk.CTkLabel(app,width=80,text="Enter barcode text").grid(row=0,column=0,pady=10)
entry=ctk.CTkEntry(app, width=160)
entry.grid(column=0,row=1,pady=10)

BarcodeLabel = ctk.CTkLabel(app, text="")

button = ctk.CTkButton(app, text="Create Barcode",command=lambda: GenerateBarcode(entry.get(),BarcodeLabel))
button.grid(column=0,row=2,pady=10)

app.mainloop()
