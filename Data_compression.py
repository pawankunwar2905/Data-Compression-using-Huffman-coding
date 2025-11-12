import tkinter as tk
from tkinter import ttk, messagebox
import heapq
from collections import Counter

# ---------------- Huffman Node Class ----------------
class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq


# ---------------- Huffman Functions ----------------
def build_huffman_tree(text):
    frequency = Counter(text)
    heap = [Node(ch, freq) for ch, freq in frequency.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = Node(None, left.freq + right.freq)
        merged.left = left
        merged.right = right
        heapq.heappush(heap, merged)

    return heap[0]


def generate_codes(node, current_code="", codes={}):
    if node is None:
        return
    if node.char is not None:
        codes[node.char] = current_code
    generate_codes(node.left, current_code + "0", codes)
    generate_codes(node.right, current_code + "1", codes)
    return codes


def huffman_encode(text):
    if not text:
        return "", {}, None
    root = build_huffman_tree(text)
    codes = generate_codes(root)
    encoded_text = ''.join(codes[ch] for ch in text)
    return encoded_text, codes, root


def huffman_decode(encoded_text, root):
    decoded = ""
    current = root
    for bit in encoded_text:
        current = current.left if bit == '0' else current.right
        if current.char is not None:
            decoded += current.char
            current = root
    return decoded


# ---------------- Tkinter GUI ----------------
def compress_text():
    text = input_text.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("⚠ Warning", "Please enter text to compress!")
        return

    encoded, codes, root = huffman_encode(text)
    decoded = huffman_decode(encoded, root)

    original_bits = len(text) * 8
    compressed_bits = len(encoded)
    ratio = (1 - compressed_bits / original_bits) * 100

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, f"🔹 Encoded Binary:\n{encoded}\n\n")
    output_text.insert(tk.END, f"🔹 Huffman Codes:\n{codes}\n\n")
    output_text.insert(tk.END, f"🔹 Decoded Text:\n{decoded}\n\n")
    output_text.insert(tk.END, f"📏 Original Size: {original_bits} bits\n")
    output_text.insert(tk.END, f"📉 Compressed Size: {compressed_bits} bits\n")
    output_text.insert(tk.END, f"💡 Compression Ratio: {ratio:.2f}%\n")


# ---------------- GUI Setup ----------------
root = tk.Tk()
root.title("🌈 Data Compression using Huffman Coding")
root.geometry("800x700")
root.resizable(False, False)

# ---------------- Gradient Background ----------------
gradient_frame = tk.Canvas(root, width=800, height=700)
gradient_frame.pack(fill="both", expand=True)

# Create gradient (blue to purple)
for i in range(0, 700):
    r = 155 + int(100 * i / 700)
    g = 200 - int(80 * i / 700)
    b = 255
    color = f'#{r:02x}{g:02x}{b:02x}'
    gradient_frame.create_line(0, i, 800, i, fill=color)

# ---------------- Main Frame ----------------
frame = tk.Frame(root, bg="#ffffff", bd=2, relief="ridge")
frame.place(relx=0.5, rely=0.5, anchor="center", width=720, height=620)

# ---------------- Title ----------------
title_label = tk.Label(frame, text="🧠 Data Compression using Huffman Coding",
                       font=("Helvetica", 20, "bold"), bg="#ffffff", fg="#4C1D95")
title_label.pack(pady=20)

# ---------------- Input ----------------
tk.Label(frame, text="Enter Text:", font=("Arial", 12, "bold"), bg="#ffffff", fg="#1E3A8A").pack(anchor="w", padx=25, pady=(10, 0))
input_text = tk.Text(frame, height=6, width=80, wrap=tk.WORD,
                     bg="#EEF2FF", fg="#1E293B", font=("Consolas", 11), relief="solid")
input_text.pack(padx=25, pady=5)

# ---------------- Compress Button ----------------
style = ttk.Style()
style.configure("Rounded.TButton",
                font=("Arial", 12, "bold"),
                padding=8,
                background="#6061A4",
                foreground="BLACK",
                borderwidth=0,
                relief="flat")
style.map("Rounded.TButton",
          background=[("active", "#4338CA")])

compress_button = ttk.Button(frame, text="🚀 Compress", command=compress_text, style="Rounded.TButton")
compress_button.pack(pady=15)

# ---------------- Output ----------------
tk.Label(frame, text="Output:", font=("Arial", 12, "bold"), bg="#ffffff", fg="#1E3A8A").pack(anchor="w", padx=25, pady=(10, 0))
output_text = tk.Text(frame, height=15, width=80, wrap=tk.WORD,
                      bg="#DCFCE7", fg="#065F46", font=("Consolas", 11), relief="solid")
output_text.pack(padx=25, pady=5)

# ---------------- Footer ----------------
footer = tk.Label(frame, text="Developed by Pawan Kunwar Bhati | MCA (AI/ML)",
                  font=("Arial", 10, "italic"), bg="#ffffff", fg="#6B7280")
footer.pack(pady=10)

root.mainloop()
