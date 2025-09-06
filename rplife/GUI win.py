import subprocess
import tkinter as mee
import tkinter as tk
import os

#First pattern(GLider gun)
pd = "/Users/m/Documents/Scripts/rplife"
sp = os.path.join(pd, "run_glider_gun.py")

#Second pattern (Pulsar)
sr = "/Users/m/Documents/Scripts/rplife"
sh = os.path.join(sr, "run_pulsar.py")

#Third pattern (Bunnnies)
sd = "/Users/m/Documents/Scripts/rplife"
sq = os.path.join(sd, "run_bunnies.py")

#Fourth pattern (Beacon)
so = "/Users/m/Documents/Scripts/rplife"
sl = os.path.join(so, "run_beacon.py")

#Fifth pattern (Toad)
smd = "/Users/m/Documents/Scripts/rplife"
sj = os.path.join(smd, "run_toad.py")

#Sixth pattern (Blinker)
svj = "/Users/m/Documents/Scripts/rplife"
spj = os.path.join(svj, "run_blinker.py")

#Seventh pattern (Glider)
sfg = "/Users/m/Documents/Scripts/rplife"
shj = os.path.join(sfg, "run_glider.py")

#Eigth pattern (Penta Decathlon)
sui = "/Users/m/Documents/Scripts/rplife"
sjk = os.path.join(sui, "run_penta_decathlon.py")

location = f"rplife.views import CursesView"
pattern_name = ['Glider Gun', 'Pulsar', 'Bunnies', 'Beacon', 'Toad', 'Blinker', 'Glider', 'Penta Decathlon']

with open(location, "w") as t:
    t.write(f"""
from rplife.views import CursesView
from rplife.patterns import get_pattern

CursesView(get_pattern('{pattern_name}'), gen=100).show()
""".strip())

def run_in_terminal(patterno):

    pattern_files = {
        'Glider Gun': sp,
        'Pulsar': sh,
        'Bunnies': sq,
        'Beacon': sl,
        'Toad': sj,
        'Blinker': spj,
        'Glider': shj,
        'Penta Decathlon': sjk
    }
    path_dir = "/Users/m/Documents/Scripts/rplife"

    file_path = pattern_files[patterno]
    command = f'''
    osascript -e 'tell application "Terminal" to do script "cd {path_dir} && python3 {file_path}; echo \\"Press Enter to close...\\"; read"'
    '''
    subprocess.run(command, shell=True)

root = mee.Tk()
root.title("Game Of Life")
root.geometry("300x100")

pattern_filesu = {
    'Glider Gun': sp,
    'Pulsar': sh,
    'Bunnies': sq,
    'Beacon': sl,
    'Toad': sj,
    'Blinker': spj,
    'Glider': shj,
    'Penta Decathlon': sjk
}
print("Patterns in list:", pattern_name)
print("Patterns in dictionary:", list(pattern_filesu.keys()))

def create_pattern_button(patterno):
    return mee.Button(
        root,
        text=patterno,
        command=lambda: run_in_terminal(patterno),
        activebackground="red",
        activeforeground="black",
        anchor="center",
        bd=3,
        bg="black",
        cursor="hand2",
        disabledforeground="black",
        fg="red",
        font=("Arial", 12),
        height=2,
        highlightthickness=2,
        justify="center",
        overrelief="raised",
        padx=5,
        width=14,
        wraplength=500,
    )

for pattern in pattern_name:
    button = create_pattern_button(pattern)
    button.pack(padx=23, pady=23)

root.mainloop()