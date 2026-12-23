import tkinter as tk
from src.backend import change_version

from tkinter import ttk

class Popup(tk.Toplevel):
    frame_root = None
    def __init__(self, master, title = "Please Type",desc= None, **kwargs):

        super().__init__(master,kwargs)
        self.title("Enter Path")
        self.frame_root = tk.Frame(self)

        self.frame_root.pack()
        self.basicSet(self.frame_root, title=title,desc=desc)

        ##To keep Popup Window on Top + Pause Previous Windows
        self.transient(master)   #Set window to be top of main Window

        self.grab_set()          #Hijacks the commands from Main Window(Prevents any inputs on main window)
        master.wait_window(self) #Pauses The Main Window Until Destroyed(Finished)
    # def waitWindow(self):
    #    master.wait_window(self)
    def basicSet(self, wrapper : tk.Frame = None, title = "Please Type", desc = "None"):
        frame_bs = tk.Frame(wrapper)
        frame_bs.pack()

        label_showcase = tk.Label(frame_bs, text="Insert Path to \"bcc-common.toml\" file", font=("Arial", 15))
        label_showcase.pack()
        entry_var = tk.StringVar()
        self.entry = tk.Entry(frame_bs, textvariable=entry_var)
        self.entry.insert(0, "None")
        self.entry.pack()

        button_enter = tk.Button(frame_bs, text="Submit", command= self.button_submit)
        button_enter.pack()

    def button_submit(self):
        self.result = self.entry.get()
        self.destroy()

class Main(tk.Frame):
    entry_name = None
    entry_version = None
    def __init__(self, master = None, **kwargs):

        super().__init__(master, **kwargs)
        t = Popup(self)
        path = t.result
        del t
        self.entry_name = None
        self.entry_version = None
        configs = self.retrieveData(path)
        print(configs)
        frame_main = tk.Frame(self)
        frame_main.config(highlightthickness=0.5, highlightbackground="black")
        server_name = configs['modpackName']
        server_version = configs['modpackVersion']

        #Frame - Name
        frame_name = tk.Frame(frame_main)
        label_name= tk.Label(frame_name, text="Server Name: ",font=("Arial", 20), padx=12)
        text_name= tk.Text(frame_name,font=("Arial",20), width=20, height=1)
        text_name.insert("1.0",server_name)
        label_name.pack(side="left")
        text_name.pack(side="right")
        frame_name.pack()

        #Frame - Version
        frame_version = tk.Frame(frame_main)
        label_version = tk.Label(frame_version, text="Server Version: ", font = ("Arial", 20))
        text_version = tk.Text(frame_version, width=20, height=1, font=("Arial",20))
        text_version.insert("1.0", server_version)
        label_version.pack(side="left")
        text_version.pack(side="right")
        frame_version.pack()

        #Add ServerButtons
        frame_changes = tk.Frame(self)
        #test=tk.Button(frame_changes, text="test")
        #test.pack(side="right")


        frame_main.pack(padx=10, pady=10, fill="x", side="left")

        frame_barrier = tk.Frame(self, bg="#000000", width=2, bd=0, highlightthickness=0)
        frame_barrier.pack(side="left", fill="y", padx=8)

        frame_changes.pack(side="right")
        self.add_ServerName(frame_changes, text_name.get("1.0", "end-1c"))
        self.add_ServerVersion(frame_changes, text_version.get("1.0", "end-1c"))

        #Confirmation?
        button_enter = tk.Button(frame_changes, text="Submit", command= lambda: self.ConfirmChanges(path))
        button_enter.pack()
    def retrieveData(self, filepath) -> dict:
        configs = change_version.DataFromFile(filepath)
        important_data = {"modpackName": configs['general']['modpackName'],
                          "modpackVersion": configs['general']['modpackVersion']}
        return important_data

    def add_ServerName(self, dedicated_frame, current_name):
        frame_sn = tk.Frame(dedicated_frame)
        frame_sn.pack()

        label_showcase = tk.Label(frame_sn, text="New Server Name", font=("Arial",10))
        label_showcase.pack()
        entry_var = tk.StringVar()
        self.entry_name = tk.Entry(frame_sn, textvariable=entry_var)
        self.entry_name.insert(0, current_name)
        self.entry_name.pack()


    def add_ServerVersion(self, dedicated_frame, current_version):
        frame_sv = tk.Frame(dedicated_frame)
        frame_sv.pack()
        label_showcase = tk.Label(frame_sv, text="New Server Version", font=("Arial",10))
        label_showcase.pack()
        entry_var = tk.StringVar()
        self.entry_version = tk.Entry(frame_sv, textvariable=entry_var)
        self.entry_version.insert(0, current_version)
        self.entry_version.pack()


    def ConfirmChanges(self, filepath):
        configs = change_version.DataFromFile(filepath)
        configs['general']['modpackName'] = self.entry_name.get()
        configs['general']['modpackVersion'] = self.entry_version.get()
        print(configs)
        change_version.DataToFile(configs,filepath)
        #self.transient(master)   #Set window to be top of main Window

        #self.grab_set()          #Hijacks the commands from Main Window(Prevents any inputs on main window)
        #master.wait_window(self)
        None
if __name__ == "__main__":
    root= tk.Tk()
    main =  Main(root)
    root.title("Update Modpack Version Check")
    main.pack()
    root.mainloop()