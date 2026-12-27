
import os, re, sys, time, queue, threading, subprocess, webbrowser
from pathlib import Path
import tkinter as tk
from tkinter import messagebox

try:
    import pyttsx3
except Exception:
    pyttsx3 = None
try:
    import speech_recognition as sr
except Exception:
    sr = None
try:
    import psutil
except Exception:
    psutil = None

ALIASES = {
    "notepad":"notepad.exe", "calculator":"calc.exe", "paint":"mspaint.exe",
    "cmd":"cmd.exe", "command prompt":"cmd.exe", "task manager":"taskmgr.exe",
    "vs code":"code.exe", "visual studio code":"code.exe",
    "chrome":"chrome.exe", "google chrome":"chrome.exe",
    "edge":"msedge.exe", "microsoft edge":"msedge.exe",
    "firefox":"firefox.exe", "vlc":"vlc.exe", "spotify":"spotify.exe",
    "word":"winword.exe", "excel":"excel.exe", "powerpoint":"powerpnt.exe",
}
SITES = {"youtube":"https://youtube.com", "google":"https://google.com",
         "gmail":"https://mail.google.com", "whatsapp":"https://web.whatsapp.com",
         "github":"https://github.com", "chatgpt":"https://chatgpt.com"}
PROTECTED = {"explorer.exe","winlogon.exe","csrss.exe","lsass.exe","services.exe",
             "smss.exe","system","dwm.exe","svchost.exe"}

def norm(s): return re.sub(r"\s+", " ", s.lower().strip())

def find_shortcut(name):
    roots = [Path(os.environ.get("APPDATA",""))/"Microsoft/Windows/Start Menu/Programs",
             Path(os.environ.get("PROGRAMDATA",""))/"Microsoft/Windows/Start Menu/Programs"]
    files=[]
    for root in roots:
        if root.exists():
            try: files.extend(root.rglob("*.lnk"))
            except Exception: pass
    for p in files:
        if norm(p.stem)==name: return p
    for p in files:
        if name in norm(p.stem): return p
    return None

class Jarvis:
    def __init__(self, root):
        self.root=root; root.title("J.A.R.V.I.S. | Desktop Assistant")
        root.geometry("960x650"); root.minsize(780,540); root.configure(bg="#071321")
        self.q=queue.Queue(); self.listening=False; self.engine=None
        if pyttsx3:
            try: self.engine=pyttsx3.init(); self.engine.setProperty("rate",175)
            except Exception: pass
        self.build(); root.after(150,self.poll)
        self.say("JARVIS online. Ready for your command.")

    def build(self):
        tk.Label(self.root,text="J.A.R.V.I.S.",font=("Segoe UI",28,"bold"),
                 fg="#55dcff",bg="#071321").pack(pady=(22,0))
        tk.Label(self.root,text="WINDOWS DESKTOP ASSISTANT  /  SYSTEM ONLINE",
                 font=("Segoe UI",10,"bold"),fg="#82a9c0",bg="#071321").pack(pady=5)
        panel=tk.Frame(self.root,bg="#0b2033",highlightbackground="#1a536e",highlightthickness=1)
        panel.pack(fill="both",expand=True,padx=28,pady=20)
        self.orb=tk.Canvas(panel,width=150,height=150,bg="#0b2033",highlightthickness=0)
        self.orb.pack(pady=(18,4))
        for a in (8,22,39):
            self.orb.create_oval(a,a,150-a,150-a,outline="#39c9ef",width=2)
        self.orb.create_text(75,75,text="J",fill="#c1f8ff",font=("Segoe UI",42,"bold"))
        tk.Label(panel,text="READY FOR YOUR COMMAND",fg="#a6cddd",bg="#0b2033",
                 font=("Segoe UI",11,"bold")).pack(pady=(0,15))
        row=tk.Frame(panel,bg="#0b2033"); row.pack(fill="x",padx=25)
        self.var=tk.StringVar()
        ent=tk.Entry(row,textvariable=self.var,font=("Segoe UI",13),bg="#102b42",
                     fg="white",insertbackground="white",relief="flat")
        ent.pack(side="left",fill="x",expand=True,ipady=13,padx=(0,8))
        ent.bind("<Return>",lambda e:self.submit())
        self.button(row,"EXECUTE",self.submit).pack(side="left",padx=4)
        self.button(row,"LISTEN",self.listen).pack(side="left",padx=4)
        tk.Label(panel,text="ACTIVITY LOG",fg="#55dcff",bg="#0b2033",
                 font=("Segoe UI",10,"bold")).pack(anchor="w",padx=25,pady=(20,5))
        self.logbox=tk.Text(panel,height=10,bg="#06111d",fg="#c8e6f4",
                            font=("Consolas",10),relief="flat",state="disabled")
        self.logbox.pack(fill="both",expand=True,padx=25,pady=(0,20))
        tk.Label(self.root,text="Try: open chrome  |  open youtube  |  close notepad  |  help",
                 fg="#7898ae",bg="#071321",font=("Segoe UI",9)).pack(pady=(0,12))

    def button(self,parent,label,fn):
        return tk.Button(parent,text=label,command=fn,bg="#15435e",fg="#b9f2ff",
                         activebackground="#216789",relief="flat",
                         font=("Segoe UI",9,"bold"),padx=16,pady=11,cursor="hand2")

    def log(self,s):
        self.logbox.config(state="normal")
        self.logbox.insert("end",time.strftime("[%H:%M:%S] ")+s+"\\n")
        self.logbox.see("end"); self.logbox.config(state="disabled")

    def say(self,s):
        self.log("JARVIS: "+s)
        if self.engine:
            threading.Thread(target=self.speak,args=(s,),daemon=True).start()

    def speak(self,s):
        try: self.engine.say(s); self.engine.runAndWait()
        except Exception: pass

    def submit(self):
        s=self.var.get().strip(); self.var.set("")
        if s:
            self.log("YOU: "+s)
            threading.Thread(target=self.command,args=(s,),daemon=True).start()

    def command(self,raw):
        c=norm(raw)
        if c in ("help","commands","what can you do"):
            self.say("I can open and close supported Windows apps, open websites, search Google, and tell the time.")
        elif c in ("hello","hi","hello jarvis","hey jarvis"): self.say("Hello. I am ready.")
        elif "time" in c: self.say("The time is "+time.strftime("%I:%M %p"))
        elif c in ("date","today's date","what is the date"): self.say("Today is "+time.strftime("%A, %d %B %Y"))
        elif c.startswith("search for "):
            q=raw[11:].strip()
            from urllib.parse import quote
            webbrowser.open("https://www.google.com/search?q="+quote(q)); self.say("Searching for "+q)
        elif c.startswith(("open ","launch ")):
            target=c.split(" ",1)[1]; self.open_target(target)
        elif c.startswith("close "): self.close_target(c[6:].strip())
        elif c in ("exit","shutdown jarvis"): self.root.after(0,self.root.destroy)
        else: self.say("I do not know that command yet. Say help for examples.")

    def open_target(self,target):
        try:
            if target in SITES:
                webbrowser.open(SITES[target]); self.say("Opening "+target); return
            if target.startswith(("https://","http://")):
                webbrowser.open(target); self.say("Opening website"); return
            exe=ALIASES.get(target)
            if exe:
                subprocess.Popen(["cmd","/c","start","",exe],
                                 creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
                self.say("Opening "+target); return
            shortcut=find_shortcut(target)
            if shortcut:
                os.startfile(str(shortcut)); self.say("Opening "+target); return
            self.say("Could not find "+target+". Check its Start Menu shortcut or add it to ALIASES.")
        except Exception as e: self.say("Could not open it: "+str(e))

    def close_target(self,target):
        if not psutil:
            self.say("Install requirements first to enable app closing."); return
        exe=ALIASES.get(target)
        names={exe.lower()} if exe else {target.replace(" ","").lower()+".exe",target.lower()+".exe"}
        found=[]
        for p in psutil.process_iter(["pid","name"]):
            try:
                n=(p.info["name"] or "").lower()
                if n in names and n not in PROTECTED: found.append((p.info["pid"],n))
            except (psutil.NoSuchProcess,psutil.AccessDenied): pass
        if not found: self.say("No running app process found for "+target); return
        self.q.put(("confirm", (target,found)))

    def listen(self):
        if self.listening:
            self.listening=False; self.say("Voice listening stopped."); return
        if not sr:
            messagebox.showerror("Missing package","Run install.bat, then restart JARVIS."); return
        self.listening=True; self.say("Listening. Speak a command.")
        threading.Thread(target=self.listen_loop,daemon=True).start()

    def listen_loop(self):
        r=sr.Recognizer()
        try:
            with sr.Microphone() as source:
                r.adjust_for_ambient_noise(source,duration=.5)
                while self.listening:
                    try:
                        audio=r.listen(source,timeout=4,phrase_time_limit=6)
                        words=r.recognize_google(audio)
                        self.q.put(("voice",words))
                    except sr.WaitTimeoutError: pass
                    except sr.UnknownValueError: self.q.put(("status","Could not understand. Try again."))
                    except sr.RequestError: self.q.put(("status","Speech service unavailable; check internet.")); break
        except Exception as e: self.q.put(("status","Microphone error: "+str(e)[:90]))
        self.listening=False

    def poll(self):
        try:
            while True:
                kind,data=self.q.get_nowait()
                if kind=="voice":
                    self.log("VOICE: "+data)
                    threading.Thread(target=self.command,args=(data,),daemon=True).start()
                elif kind=="status": self.say(data)
                elif kind=="confirm":
                    target,items=data
                    yes=messagebox.askyesno("Confirm closing",
                        f"Close {target} ({len(items)} process(es))?\\n\\nSave your work first. Unsaved changes may be lost.")
                    if yes:
                        count=0
                        for pid,name in items:
                            try: psutil.Process(pid).terminate(); count+=1
                            except (psutil.NoSuchProcess,psutil.AccessDenied): pass
                        self.say(f"Sent close request to {count} process(es).")
                    else: self.say("Cancelled. App remains open.")
        except queue.Empty: pass
        self.root.after(150,self.poll)

if __name__=="__main__":
    if sys.platform!="win32":
        print("Designed for Windows 10/11.")
    root=tk.Tk(); app=Jarvis(root); root.mainloop()
