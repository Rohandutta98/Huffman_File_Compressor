import tkinter as tk
from tkinter import filedialog, messagebox
from huffman_logic import HuffmanCoding

class HuffmanApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Huffman File Compressor")
        self.root.geometry("480x320")
        self.root.resizable(False, False)
        self.huffman = HuffmanCoding()

        title = tk.Label(root, text="Huffman Coding File Compressor", font=("Arial", 16, "bold"))
        title.pack(pady=15)

        btn_compress = tk.Button(
            root, text="Select Text File (.txt) to Compress",
            font=("Arial", 11), bg="#2e7d32", fg="white", width=32, height=2,
            command=self.compress_file
        )
        btn_compress.pack(pady=10)

        btn_decompress = tk.Button(
            root, text="Select Binary File (.bin) to Decompress",
            font=("Arial", 11), bg="#1565c0", fg="white", width=32, height=2,
            command=self.decompress_file
        )
        btn_decompress.pack(pady=10)

        self.status_label = tk.Label(
            root, text="Status: Ready", font=("Arial", 10),
            fg="#333333", justify="left", wraplength=420
        )
        self.status_label.pack(pady=20)

    def compress_file(self):
        file_path = filedialog.askopenfilename(
            title="Select a text file",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if not file_path:
            return

        try:
            out_path, orig_size, comp_size, ratio = self.huffman.compress(file_path)
            self.status_label.config(
                text=f"Compression Complete!\n"
                     f"Saved to: {out_path}\n"
                     f"Original: {orig_size} bytes | Compressed: {comp_size} bytes\n"
                     f"Space Saved: {ratio:.2f}%"
            )
            messagebox.showinfo("Success", f"File compressed!\nSpace saved: {ratio:.2f}%")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def decompress_file(self):
        file_path = filedialog.askopenfilename(
            title="Select a compressed .bin file",
            filetypes=[("Binary Files", "*.bin")]
        )
        if not file_path:
            return

        try:
            out_path = self.huffman.decompress(file_path)
            self.status_label.config(text=f"Decompression Complete!\nRestored file: {out_path}")
            messagebox.showinfo("Success", "File decompressed successfully!")
        except Exception as e:
            messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    app = HuffmanApp(root)
    root.mainloop()
