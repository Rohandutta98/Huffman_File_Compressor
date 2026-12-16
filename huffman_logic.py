import heapq
import os
import pickle

class HuffmanNode:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq

    def __eq__(self, other):
        if other is None or not isinstance(other, HuffmanNode):
            return False
        return self.freq == other.freq

class HuffmanCoding:
    def __init__(self):
        self.heap = []
        self.codes = {}
        self.reverse_mapping = {}

    def _reset(self):
        self.heap = []
        self.codes = {}
        self.reverse_mapping = {}

    def make_frequency_dict(self, text):
        frequency = {}
        for character in text:
            frequency[character] = frequency.get(character, 0) + 1
        return frequency

    def make_heap(self, frequency):
        for key in frequency:
            node = HuffmanNode(key, frequency[key])
            heapq.heappush(self.heap, node)

    def merge_nodes(self):
        while len(self.heap) > 1:
            node1 = heapq.heappop(self.heap)
            node2 = heapq.heappop(self.heap)
            merged = HuffmanNode(None, node1.freq + node2.freq)
            merged.left = node1
            merged.right = node2
            heapq.heappush(self.heap, merged)

    def make_codes_helper(self, root, current_code):
        if root is None:
            return
        if root.char is not None:
            code = current_code if current_code != "" else "0"
            self.codes[root.char] = code
            self.reverse_mapping[code] = root.char
            return
        self.make_codes_helper(root.left, current_code + "0")
        self.make_codes_helper(root.right, current_code + "1")

    def make_codes(self):
        root = heapq.heappop(self.heap)
        self.make_codes_helper(root, "")

    def get_encoded_text(self, text):
        return "".join(self.codes[character] for character in text)

    def pad_encoded_text(self, encoded_text):
        extra_padding = 8 - len(encoded_text) % 8
        encoded_text += "0" * extra_padding
        padded_info = "{0:08b}".format(extra_padding)
        return padded_info + encoded_text

    def get_byte_array(self, padded_encoded_text):
        b = bytearray()
        for i in range(0, len(padded_encoded_text), 8):
            byte = padded_encoded_text[i:i+8]
            b.append(int(byte, 2))
        return b

    def compress(self, input_path):
        self._reset()
        filename, _ = os.path.splitext(input_path)
        output_path = filename + ".bin"

        with open(input_path, 'r', encoding='utf-8') as file:
            text = file.read()

        if not text:
            raise ValueError("The selected file is empty.")

        frequency = self.make_frequency_dict(text)
        self.make_heap(frequency)
        self.merge_nodes()
        self.make_codes()

        encoded_text = self.get_encoded_text(text)
        padded_encoded_text = self.pad_encoded_text(encoded_text)
        byte_array = self.get_byte_array(padded_encoded_text)

        with open(output_path, 'wb') as output:
            pickle.dump((self.reverse_mapping, bytes(byte_array)), output)

        orig_size = os.path.getsize(input_path)
        comp_size = os.path.getsize(output_path)
        ratio = (1 - (comp_size / orig_size)) * 100

        return output_path, orig_size, comp_size, ratio

    def remove_padding(self, padded_encoded_text):
        padded_info = padded_encoded_text[:8]
        extra_padding = int(padded_info, 2)
        padded_encoded_text = padded_encoded_text[8:]
        return padded_encoded_text[:-1 * extra_padding]

    def decode_text(self, encoded_text):
        current_code = ""
        decoded_chars = []
        for bit in encoded_text:
            current_code += bit
            if current_code in self.reverse_mapping:
                decoded_chars.append(self.reverse_mapping[current_code])
                current_code = ""
        return "".join(decoded_chars)

    def decompress(self, input_path):
        self._reset()
        filename, _ = os.path.splitext(input_path)
        output_path = filename + "_decompressed.txt"

        with open(input_path, 'rb') as file:
            self.reverse_mapping, compressed_data = pickle.load(file)

        bit_string = "".join(bin(byte)[2:].rjust(8, '0') for byte in compressed_data)
        encoded_text = self.remove_padding(bit_string)
        decompressed_text = self.decode_text(encoded_text)

        with open(output_path, 'w', encoding='utf-8') as output:
            output.write(decompressed_text)

        return output_path