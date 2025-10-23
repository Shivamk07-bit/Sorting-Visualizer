import tkinter as tk
from tkinter import ttk
import random
import time

def draw_array(array, color_array):
    canvas.delete("all")
    c_width = 700
    c_height = 300
    x_width = c_width / (len(array) + 1)
    offset = 5
    spacing = 5
    for i, height in enumerate(array):
        x0 = i * x_width + offset + spacing
        y0 = c_height - height
        x1 = (i+1) * x_width + offset
        y1 = c_height
        canvas.create_rectangle(x0, y0, x1, y1, fill=color_array[i])
        canvas.create_text(x0+2, y0, anchor=tk.SW, text=str(height))
    root.update_idletasks()

def generate_array():
    global array
    array = [random.randint(10, 250) for _ in range(int(size_entry.get()))]
    draw_array(array, ["blue" for x in range(len(array))])

def bubble_sort():
    for i in range(len(array)-1):
        for j in range(len(array)-i-1):
            color_array = ["blue" for x in range(len(array))]
            color_array[j] = "red"
            color_array[j+1] = "red"
            draw_array(array, color_array)
            time.sleep(speed_scale.get())
            if array[j] > array[j+1]:
                array[j], array[j+1] = array[j+1], array[j]
                draw_array(array, color_array)
    draw_array(array, ["green" for x in range(len(array))])

def merge_sort(arr, l, r):
    if l < r:
        m = (l + r) // 2
        merge_sort(arr, l, m)
        merge_sort(arr, m+1, r)
        merge(arr, l, m, r)
        draw_array(array, ["orange" if x>=l and x<=r else "blue" for x in range(len(array))])
        time.sleep(speed_scale.get())

def merge(arr, l, m, r):
    left = arr[l:m+1]
    right = arr[m+1:r+1]
    i=j=0
    k=l
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            arr[k] = left[i]
            i+=1
        else:
            arr[k] = right[j]
            j+=1
        k+=1
    while i < len(left):
        arr[k] = left[i]
        i+=1
        k+=1
    while j < len(right):
        arr[k] = right[j]
        j+=1
        k+=1

def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        draw_array(array, ["purple" if x>=low and x<=high else "blue" for x in range(len(array))])
        time.sleep(speed_scale.get())
        quick_sort(arr, low, pi-1)
        quick_sort(arr, pi+1, high)

def partition(arr, low, high):
    pivot = arr[high]
    i = low-1
    for j in range(low, high):
        if arr[j] < pivot:
            i+=1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i+1], arr[high] = arr[high], arr[i+1]
    return i+1

root = tk.Tk()
root.title("Sorting Visualizer")
root.geometry("800x600")

# Frame for controls
UI_frame = tk.Frame(root, width=800, height=200)
UI_frame.pack(pady=20)

tk.Label(UI_frame, text="Array Size: ").grid(row=0, column=0, padx=5)
size_entry = tk.Entry(UI_frame)
size_entry.grid(row=0, column=1, padx=5)
size_entry.insert(0, "30")

tk.Label(UI_frame, text="Speed (s): ").grid(row=0, column=2, padx=5)
speed_scale = tk.Scale(UI_frame, from_=0.01, to=1.0, resolution=0.01, orient=tk.HORIZONTAL)
speed_scale.grid(row=0, column=3, padx=5)
speed_scale.set(0.1)

alg_menu = ttk.Combobox(UI_frame, values=["Bubble Sort", "Merge Sort", "Quick Sort"])
alg_menu.grid(row=0, column=4, padx=5)
alg_menu.current(0)

# Buttons
tk.Button(UI_frame, text="Generate Array", command=generate_array, bg="lightgreen").grid(row=1, column=0, columnspan=2, pady=10)
tk.Button(UI_frame, text="Start Sorting", command=lambda: start_sort(alg_menu.get()), bg="lightblue").grid(row=1, column=2, columnspan=2, pady=10)

# Canvas for array
canvas = tk.Canvas(root, width=700, height=350, bg="white")
canvas.pack(pady=20)

array = []

def start_sort(algorithm):
    if not array:
        return
    if algorithm == "Bubble Sort":
        bubble_sort()
    elif algorithm == "Merge Sort":
        merge_sort(array, 0, len(array)-1)
        draw_array(array, ["green" for x in range(len(array))])
    elif algorithm == "Quick Sort":
        quick_sort(array, 0, len(array)-1)
        draw_array(array, ["green" for x in range(len(array))])

root.mainloop()
