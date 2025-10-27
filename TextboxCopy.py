from tkinter import Tk, Text, Button, LEFT, RIGHT, BOTTOM, END, RIDGE
from PopupMessage import PopupMessage
from TextWidgetHighlight import TextWidgetHighlight
from CopyTextWidget import copytextwidget
twh=TextWidgetHighlight()

def do_highlight():
    twh.add(text_widget=T1, highlight_name='#1', the_text='is', bg_color='red', alpha_adjacent=False)
    twh.add(text_widget=T1, highlight_name='#2', the_text='second', bg_color='green', fg_color='white')
    twh.add(text_widget=T1, highlight_name='#3', the_text='ond', bold=True)

def copy_highlight():
    copytextwidget(from_widget=T1, to_widget=T2, copy_all=True)

root = Tk()
T1 = Text(root, height=20, width=40, borderwidth=1, bg='lightblue', font=('Courier New', 16), relief=RIDGE, bd=6)
T2 = Text(root, height=10, width=15, borderwidth=1, bg='lightyellow')
B1 = Button(root, text='Exit', command=root.destroy)
B2 = Button(root, text='Copy', command=copy_highlight)
B3 = Button(root, text='Highlight', command=do_highlight)
T1.pack(side=LEFT)
T2.pack(side=RIGHT)
B1.pack(side=BOTTOM)
B2.pack(side=BOTTOM)
B3.pack(side=BOTTOM)
T1.insert(END, 'This is a line\n, this is the second line.')
T2.insert(END, 'This is the second textbox entry.')
root.mainloop()