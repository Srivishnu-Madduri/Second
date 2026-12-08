import tkinter as Tk
root=Tk.Tk()
root.title("Circle")
widget=Tk.Canvas(root,height="400",width="300",bg="grey")
def draw_circle(widget,circle):
    print(circle)
x1=int(input("Enter x1 value:"))
y1=int(input("Enter y1 value:"))
x2=int(input("Enter x2 value:"))
y2=int(input("Enter y2 value:"))
circle=widget.create_oval(x1,y1,x2,y2)
draw_circle(widget,circle)
widget.pack()
root.mainloop()

