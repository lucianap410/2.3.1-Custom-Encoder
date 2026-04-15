

from PIL import Image


def decode_rainbow():
    try:
        im = Image.open("output.png").convert('RGB')
        print("Image found. Finalizing bit-sync...")
    except:
        print("ERROR: 'output.png' not found.")
        return


    # 1. FIND THE RED START MARKER
    start_x, start_y = 0, 0
    marker_width = 0
    found_marker = False
   
    for y in range(im.height):
        for x in range(im.width):
            r, g, b = im.getpixel((x, y))
            if r > 150 and g < 100 and b < 100:
                if not found_marker:
                    start_x, start_y = x, y
                    found_marker = True
                marker_width += 1
        if found_marker: break


    if not found_marker:
        print("FAILED: Could not find the Red Start Marker.")
        return


    block_size = marker_width


    # 2. READ THE BITS
    bits = []
    for row in range(1, 21):
        # Look slightly lower to hit the center of the circles
        y_center = start_y + (row * block_size) + (block_size // 2)
        if y_center >= im.height: break
       
        row_bits = []
        for col in range(1, 9):
            x_center = start_x + (col * block_size) + (block_size // 2)
           
            # PADDING FIX: Check if we are close to the edge but don't give up too early
            if x_center >= im.width: break


            colored_pixels = 0
            # Slightly larger search range to catch the "tail" of the message
            search_range = int(block_size // 2.5)
           
            for dy in range(-search_range, search_range):
                for dx in range(-search_range, search_range):
                    px, py = x_center + dx, y_center + dy
                    if 0 <= px < im.width and 0 <= py < im.height:
                        r, g, b = im.getpixel((px, py))
                        # More sensitive to deep colors (violet/blue)
                        if r < 240 or g < 240 or b < 240:
                            colored_pixels += 1
           
            total_area = (search_range * 2) ** 2
           
            # The "n" to "o" threshold fix:
            # A tiny circle (0) should have almost NO pixels in this range.
            # A large circle (1) should fill it significantly.
            if colored_pixels > (total_area * 0.35):
                row_bits.append(1)
            else:
                row_bits.append(0)
       
        if len(row_bits) == 8:
            bits.extend(row_bits)
            # Check if this byte was all zeros (end of message)
            if sum(row_bits) == 0: break
        else:
            break


    # 3. CONVERT TO ENGLISH
    decoded_text = ""
    for i in range(0, len(bits), 8):
        byte = bits[i:i+8]
        binary_str = "".join(map(str, byte))
        char_code = int(binary_str, 2)
        if 32 <= char_code <= 126:
            decoded_text += chr(char_code)


    print("-" * 30)
    print(f"DECODED MESSAGE: {decoded_text}")
    print("-" * 30)


    im.crop((start_x, start_y, start_x + (block_size*10), y_center + block_size)).show()


decode_rainbow()



