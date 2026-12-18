"""Windows standalone graphical installer for Arachnophobia mode by TakuDev."""
import contextlib
import json
import locale
import os
import queue
import re
import sys
import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

import installer

TEXT = {
    'FR': {
        'path': 'Fichier du jeu : dmc1-0.nbz', 'browse': 'Parcourir…',
        'install': 'Installer', 'restore': 'Restaurer', 'check': 'Vérifier',
        'intro': 'Ferme le jeu avant de commencer. Une sauvegarde est créée automatiquement.\nPetites araignées (mission 2) et cinématiques : encore présentes.',
        'confirm': 'Le jeu doit être fermé. Continuer ?', 'busy': 'Opération en cours…',
        'done': 'Opération terminée.', 'error': 'Échec de l’opération',
        'original': 'Archive compatible : le mod peut être installé.',
        'patched': 'Arachnophobia mode est déjà installé.',
        'backup': 'Sauvegarde originale vérifiée.',
        'missing': 'Sélectionne un fichier dmc1-0.nbz existant.',
        'close': 'Attends la fin de l’opération avant de fermer cette fenêtre.',
        'permission': 'Accès refusé. Ferme cette fenêtre, puis relance l’installateur avec clic droit > Exécuter en tant qu’administrateur.',
    },
    'EN': {
        'path': 'Game file: dmc1-0.nbz', 'browse': 'Browse…',
        'install': 'Install', 'restore': 'Restore', 'check': 'Check',
        'intro': 'Close the game before starting. An original backup is created automatically.\nSmall spiders (mission 2) and cutscenes: still present.',
        'confirm': 'The game must be closed. Continue?', 'busy': 'Working…',
        'done': 'Operation completed.', 'error': 'Operation failed',
        'original': 'Compatible archive: the mod can be installed.',
        'patched': 'Arachnophobia mode is already installed.',
        'backup': 'Original backup verified.',
        'missing': 'Select an existing dmc1-0.nbz file.',
        'close': 'Wait for the operation to finish before closing this window.',
        'permission': 'Access denied. Close this window, then right-click the installer > Run as administrator.',
    },
}


def find_archive():
    """Search registered Steam libraries; no recursive drive scan."""
    roots = [installer.DEFAULT.parents[5]]
    if os.name == 'nt':
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r'Software\Valve\Steam') as key:
                roots.insert(0, Path(winreg.QueryValueEx(key, 'SteamPath')[0]))
        except OSError:
            pass
    for root in list(roots):
        try:
            content = (root / 'steamapps/libraryfolders.vdf').read_text(encoding='utf8')
            roots.extend(Path(p.replace('\\\\', '\\')) for p in re.findall(r'"path"\s*"([^"]+)"', content))
        except OSError:
            pass
    for root in roots:
        candidate = root / 'steamapps/common/Devil May Cry HD Collection/data/dmc1/dmc1-0.nbz'
        if candidate.is_file():
            return candidate
    return installer.DEFAULT


class LogWriter:
    def __init__(self, events):
        self.events = events

    def write(self, text):
        if text:
            self.events.put(('log', text))
        return len(text)

    def flush(self):
        pass


class App:
    def __init__(self, root):
        self.root = root
        self.events = queue.Queue()
        self.busy = False
        self.root.title('Arachnophobia mode 0.1 — TakuDev')
        self.root.geometry('760x470')
        self.root.minsize(660, 430)
        language = (locale.getlocale()[0] or '').lower()
        self.lang = tk.StringVar(value='FR' if language.startswith('fr') else 'EN')
        self.path = tk.StringVar(value=str(find_archive()))
        frame = ttk.Frame(root, padding=18)
        frame.pack(fill='both', expand=True)
        ttk.Label(frame, text='Arachnophobia mode', font=('Segoe UI', 19, 'bold')).pack(anchor='w')
        ttk.Label(frame, text='Devil May Cry 1 • HD Collection • PC / Steam | TakuDev').pack(anchor='w')
        self.language = ttk.Combobox(frame, textvariable=self.lang, values=['FR', 'EN'], state='readonly', width=6)
        self.language.pack(anchor='e')
        self.language.bind('<<ComboboxSelected>>', lambda _: self.translate())
        self.intro = ttk.Label(frame, wraplength=700)
        self.intro.pack(anchor='w', pady=(8, 14))
        self.path_label = ttk.Label(frame)
        self.path_label.pack(anchor='w')
        row = ttk.Frame(frame)
        row.pack(fill='x', pady=(4, 12))
        self.entry = ttk.Entry(row, textvariable=self.path)
        self.entry.pack(side='left', fill='x', expand=True)
        self.browse = ttk.Button(row, command=self.select_file)
        self.browse.pack(side='left', padx=(8, 0))
        actions = ttk.Frame(frame)
        actions.pack(fill='x')
        self.buttons = {}
        for action in ('install', 'restore', 'check'):
            button = ttk.Button(actions, command=lambda a=action: self.run(a))
            button.pack(side='left', padx=(0, 8))
            self.buttons[action] = button
        self.progress = ttk.Progressbar(frame, mode='indeterminate')
        self.progress.pack(fill='x', pady=12)
        self.log = tk.Text(frame, height=8, wrap='word', state='disabled')
        self.log.pack(fill='both', expand=True)
        self.translate()
        root.protocol('WM_DELETE_WINDOW', self.close)
        root.after(100, self.poll)

    def translate(self):
        self.t = TEXT[self.lang.get()]
        self.intro.config(text=self.t['intro'])
        self.path_label.config(text=self.t['path'])
        self.browse.config(text=self.t['browse'])
        for action, button in self.buttons.items():
            button.config(text=self.t[action])

    def select_file(self):
        selected = filedialog.askopenfilename(title=self.t['path'], filetypes=[('DMC1 archive', '*.nbz')])
        if selected:
            self.path.set(selected)

    def run(self, action):
        if self.busy:
            return
        path = Path(self.path.get().strip().strip('"'))
        if not path.is_file() or path.name.lower() != 'dmc1-0.nbz':
            messagebox.showerror(self.t['error'], self.t['missing'])
            return
        if action != 'check' and not messagebox.askyesno(self.t[action], self.t['confirm']):
            return
        self.busy = True
        for widget in [*self.buttons.values(), self.entry, self.browse, self.language]:
            widget.config(state='disabled')
        self.progress.start()
        self.events.put(('log', self.t['busy'] + '\n'))
        threading.Thread(target=self.worker, args=(action, path, dict(self.t)), daemon=True).start()

    def worker(self, action, path, t):
        try:
            manifest = json.loads(installer.PATCH.read_text(encoding='utf8'))
            with contextlib.redirect_stdout(LogWriter(self.events)):
                if action == 'install':
                    installer.install(path, manifest)
                elif action == 'restore':
                    installer.restore(path, manifest)
                else:
                    try:
                        installer.inspect(path, manifest, 'before')
                        print(t['original'])
                    except ValueError:
                        installer.inspect(path, manifest, 'after')
                        print(t['patched'])
                    backup = path.with_name(path.name + '.arachno-backup')
                    if backup.exists():
                        installer.inspect(backup, manifest, 'before')
                        print(t['backup'])
            self.events.put(('done', t['done']))
        except Exception as exc:
            detail = t['permission'] if isinstance(exc, PermissionError) else str(exc)
            self.events.put(('error', detail))

    def poll(self):
        try:
            while True:
                kind, text = self.events.get_nowait()
                self.log.config(state='normal')
                self.log.insert('end', text + ('\n' if kind != 'log' else ''))
                self.log.see('end')
                self.log.config(state='disabled')
                if kind in ('done', 'error'):
                    self.busy = False
                    self.progress.stop()
                    for widget in [*self.buttons.values(), self.entry, self.browse]:
                        widget.config(state='normal')
                    self.language.config(state='readonly')
                    if kind == 'error':
                        messagebox.showerror(self.t['error'], text)
                    else:
                        messagebox.showinfo('Arachnophobia mode', text)
        except queue.Empty:
            pass
        self.root.after(100, self.poll)

    def close(self):
        if self.busy:
            messagebox.showinfo('Arachnophobia mode', self.t['close'])
        else:
            self.root.destroy()


if __name__ == '__main__':
    if '--self-test' in sys.argv:
        # Exercise bundled imports, manifest and Tcl/Tk without touching game files.
        manifest = json.loads(installer.PATCH.read_text(encoding='utf8'))
        assert manifest['models']
        root = tk.Tk()
        root.withdraw()
        app = App(root)
        root.update()
        root.destroy()
    else:
        App(tk.Tk()).root.mainloop()
