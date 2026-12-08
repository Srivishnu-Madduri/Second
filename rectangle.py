import tkinter as tk
root=tk.Tk()
root.title("Rectangle")
widget=tk.Canvas(root,height=700,width=400,bg="grey")

def draw_rectangle(widget,rect):
    print(rect)
    widget.pack()
x1=int(input("Enter a x1 value:"))
y1=int(input("Enter y1 value:"))
x2=int(input("Enter x2 value:"))
y2=int(input("Enter y2 value:"))
rect=widget.create_rectangle(x1,y1,x2,y2,fill="blue")
draw_rectangle(widget,rect)
root.mainloop()
