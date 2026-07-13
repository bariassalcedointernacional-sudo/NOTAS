import tkinter as tk
from tkinter import filedialog


#funciones call back
def nuevo_archivo():
    area_de_texto.delete(1.0,tk.END)
    
def abrir_archivo():
    global texto_actual
    texto_actual = filedialog.askopenfilename(defaultextension=".txt",filetypes=[("Archivos de textos", "*.txt"),
                                                                                 ("Archivos de python", "*.py"),      
                                                                                 ("todos","*.*")])
    with open(texto_actual,"r",encoding="UTF-8") as file:
        area_de_texto.insert(tk.INSERT,file.read())
def guardar_archivo():
    global texto_actual
    if texto_actual:
            try:
                with open(texto_actual, "w",encoding="utf-8") as file:
                    file.write(area_de_texto.get(1.0,tk.END))
            except:
                print("NO SE PUEDE GUARDAR EL ARCHIVO")
                    
def guardar_como():
    nueva_ruta = filedialog.asksaveasfilename(defaultextension=".txt",filetypes=[("Archivos de textos", "*.txt"),
                                                                                 ("Archivos de python", "*.py"),      
                                                                                 ("todos","*.*")])
    if nueva_ruta:
        with open(nueva_ruta, "w",encoding="utf-8") as file:
                    file.write(area_de_texto.get(1.0,tk.END))
        
    print(nueva_ruta)
     

def nuevo_copiar():
    area_de_texto.event_generate("<<Copy>>")
def nuevo_pegar():

    area_de_texto.event_generate("<<Paste>>")
def nuevo_cortar():

    area_de_texto.event_generate("<<Cut>>")
#-----------------------------------
ventana = tk.Tk()
ventana.title("Block de Notas")
ventana.geometry("500x500")
menu = tk.Menu(ventana)
ventana.config(menu=menu)
texto_actual = ""
archivo=tk.Menu(menu)
menu.add_cascade(label="Archivo",menu=archivo)

edicion=tk.Menu(menu)
menu.add_cascade(label="Edicion",menu=edicion)

area_de_texto = tk.Text(ventana)
area_de_texto.pack(fill=tk.BOTH,expand=True)

archivo.add_command(label="Nuevo",command= nuevo_archivo)
archivo.add_command(label="ARCHIVO",command= abrir_archivo)
archivo.add_command(label="GUARDAR",command= guardar_archivo)
archivo.add_command(label="GUARDAR COMO",command= guardar_como)


edicion.add_command(label="copiar",command= nuevo_copiar)
edicion.add_command(label="pegar",command= nuevo_pegar)
edicion.add_command(label="cortar",command= nuevo_cortar)

ventana.mainloop()
