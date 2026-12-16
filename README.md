Huffman Coding File Compressor

A desktop file compression and decompression application built in Python using Huffman Coding (a lossless data compression greedy algorithm) and a Tkinter graphical user interface.

Preview


Key Features

• Lossless Compression & Decompression: Compresses plain text files (.txt) into compact binary files (.bin) and restores them with 100% character accuracy.
• Interactive Desktop GUI: Simple point-and-click interface built with Python's tkinter library—no command-line arguments required.
• Real-Time Compression Metrics: Displays original size, compressed size, and exact space-saved percentage immediately after compression.
• Zero External Dependencies: Built entirely with Python standard libraries (heapq, os, pickle, tkinter).

How It Works

1. Frequency Analysis: Scans the input text and builds a frequency dictionary for every unique character.
2. Min-Heap & Huffman Tree: Inserts characters into a priority queue (heapq) and repeatedly merges the two lowest-frequency nodes to build an optimal binary tree.
3. Prefix Code Assignment: Traverses the tree (0 for left, 1 for right) so frequent characters receive shorter binary codes and rare characters receive longer codes.
4. Bit Packing & Serialization: Pads the encoded bitstream to full 8-bit bytes and stores the decoding map alongside the compressed bytes using pickle.

Complexity Analysis

• Time Complexity: \(O(n \log k)\), where n is the total number of characters in the file and k is the number of unique characters.
• Space Complexity: O(k) to store the frequency table and Huffman tree nodes.

Project Structure

Show Code
Download diagram SVG

How to Run

1. Clone the repository:bash
git clone https://github.com/<Rohandutta98>/Huffman_File_Compressor.git
cd Huffman_File_Compressor
Use code with caution.
2. Run the GUI application (requires Python 3.8+):bash
python gui.py
Use code with caution.
3. Click Select Text File (.txt) to Compress to generate a .bin file, or Select Binary File (.bin) to Decompress to restore the original text.