from PIL import Image

class Steganography:
    """
    A class to handle the embedding and extraction of messages in images.
    """

    def _text_to_binary(self, text):
        """Converts a string to its binary representation."""
        binary_message = ''.join(format(ord(char), '08b') for char in text)
        return binary_message + '1111111111111110'  # Add a delimiter to mark the end of the message

    def _binary_to_text(self, binary):
        """Converts a binary string back to text."""
        message = ""
        try:
            delimiter = '1111111111111110'
            delimiter_index = binary.find(delimiter)
            if delimiter_index != -1:
                binary = binary[:delimiter_index]
            
            for i in range(0, len(binary), 8):
                byte = binary[i:i+8]
                if len(byte) == 8:
                    message += chr(int(byte, 2))
        except ValueError:
            return "Could not decode the message."
        return message

    def embed_message(self, image_path, message, output_path):
        """
        Embeds a message into an image and saves the new image.
        """
        try:
            img = Image.open(image_path, 'r')
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            width, height = img.size
            binary_message = self._text_to_binary(message)
            
            if width * height * 3 < len(binary_message):
                return "Error: Image is too small for the message."
            
            pixels = list(img.getdata())
            new_pixels = []
            data_index = 0

            for pixel in pixels:
                if data_index < len(binary_message):
                    r_bit = int(binary_message[data_index]) if data_index < len(binary_message) else (pixel[0] & 1)
                    g_bit = int(binary_message[data_index + 1]) if data_index + 1 < len(binary_message) else (pixel[1] & 1)
                    b_bit = int(binary_message[data_index + 2]) if data_index + 2 < len(binary_message) else (pixel[2] & 1)
                    
                    r = pixel[0] & ~1 | r_bit
                    g = pixel[1] & ~1 | g_bit
                    b = pixel[2] & ~1 | b_bit
                    
                    new_pixels.append((r, g, b))
                    data_index += 3
                else:
                    new_pixels.append(pixel)

            new_img = Image.new(img.mode, img.size)
            new_img.putdata(new_pixels)
            new_img.save(output_path)
            
            return f"Message successfully embedded and saved to {output_path}"
        except Exception as e:
            return f"An error occurred: {e}"

    def extract_message(self, image_path):
        """
        Extracts a hidden message from an image.
        """
        try:
            img = Image.open(image_path, 'r')
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            pixels = list(img.getdata())
            binary_message = ""
            
            for pixel in pixels:
                binary_message += str(pixel[0] & 1)
                binary_message += str(pixel[1] & 1)
                binary_message += str(pixel[2] & 1)
                if '1111111111111110' in binary_message[-16:]:
                    break

            message = self._binary_to_text(binary_message)
            return message
        except Exception as e:
            return f"An error occurred: {e}"