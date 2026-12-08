
from luma.core.interface.serial import i2c
from luma.oled.device import ssd1306
from PIL import Image, ImageDraw


class LilGuyDisplay:
    def __init__(self):
        serial = i2c(port=1, address=0x3C)
        self.device = ssd1306(serial)
        self.width = 128
        self.height = 64

    def show_face(self, mood, personality="Curious"):
        image = Image.new("1", (128, 64), 0)
        draw = ImageDraw.Draw(image)

        personality = personality.lower()
        mood = mood.lower()

        if mood == "sleepy":
            self._sleeping_face(draw, personality)

        elif personality == "grumpy":
            self._grumpy_face(draw, mood)

        elif personality == "affectionate":
            self._affectionate_face(draw, mood)

        else:
            self._curious_face(draw, mood)

        self.device.display(image)

    # CURIOUS PERSONALITY
    def _curious_face(self, draw, mood):
        if mood == "happy":
            # Big round eyes
            draw.ellipse((30, 12, 55, 37), outline=255, width=3)
            draw.ellipse((73, 12, 98, 37), outline=255, width=3)
            draw.ellipse((39, 20, 46, 29), fill=255)
            draw.ellipse((82, 20, 89, 29), fill=255)
            self._smile(draw)

        elif mood == "annoyed":
            # Raised eyebrows and a pout
            draw.line((30, 12, 55, 17), fill=255, width=3)
            draw.line((73, 17, 98, 12), fill=255, width=3)
            draw.ellipse((35, 20, 53, 38), outline=255, width=2)
            draw.ellipse((75, 20, 93, 38), outline=255, width=2)
            self._frown(draw)

        elif mood == "awake":
            # Excited wide eyes
            draw.ellipse((27, 8, 57, 40), outline=255, width=3)
            draw.ellipse((71, 8, 101, 40), outline=255, width=3)
            draw.ellipse((39, 19, 47, 29), fill=255)
            draw.ellipse((83, 19, 91, 29), fill=255)
            self._smile(draw)

        else:
            # Curious neutral expression
            draw.ellipse((32, 15, 55, 38), outline=255, width=2)
            draw.ellipse((73, 15, 96, 38), outline=255, width=2)
            draw.ellipse((41, 22, 47, 30), fill=255)
            draw.ellipse((82, 22, 88, 30), fill=255)
            draw.ellipse((59, 43, 69, 49), outline=255, width=2)

    # GRUMPY PERSONALITY
    def _grumpy_face(self, draw, mood):
        if mood == "happy":
            # Reluctant smile
            draw.line((29, 15, 55, 21), fill=255, width=3)
            draw.line((73, 21, 99, 15), fill=255, width=3)
            draw.ellipse((36, 22, 54, 35), outline=255, width=2)
            draw.ellipse((74, 22, 92, 35), outline=255, width=2)
            draw.arc((47, 35, 81, 57), start=0, end=180, fill=255, width=2)

        elif mood == "annoyed":
            # Angry eyes and deep frown
            draw.line((28, 12, 56, 24), fill=255, width=4)
            draw.line((100, 12, 72, 24), fill=255, width=4)
            draw.ellipse((36, 23, 55, 36), fill=255)
            draw.ellipse((73, 23, 92, 36), fill=255)
            draw.arc((43, 42, 85, 65), start=180, end=360, fill=255, width=3)

        elif mood == "awake":
            # Alert but unimpressed
            draw.line((29, 13, 55, 19), fill=255, width=3)
            draw.line((73, 19, 99, 13), fill=255, width=3)
            draw.ellipse((36, 20, 55, 39), outline=255, width=2)
            draw.ellipse((73, 20, 92, 39), outline=255, width=2)
            draw.line((53, 48, 75, 48), fill=255, width=2)

        else:
            # Half-lidded neutral eyes
            draw.arc((32, 17, 58, 43), start=180, end=360, fill=255, width=3)
            draw.arc((70, 17, 96, 43), start=180, end=360, fill=255, width=3)
            draw.line((42, 34, 52, 34), fill=255, width=2)
            draw.line((76, 34, 86, 34), fill=255, width=2)
            draw.line((54, 49, 74, 49), fill=255, width=2)

    # AFFECTIONATE PERSONALITY
    def _affectionate_face(self, draw, mood):
        if mood == "happy":
            # Heart eyes and a big smile
            self._heart(draw, 43, 25, 10)
            self._heart(draw, 85, 25, 10)
            draw.arc((38, 29, 90, 62), start=0, end=180, fill=255, width=3)

        elif mood == "annoyed":
            # Sad, disappointed eyes
            draw.arc((29, 18, 58, 43), start=180, end=350, fill=255, width=3)
            draw.arc((70, 18, 99, 43), start=190, end=360, fill=255, width=3)
            draw.ellipse((40, 27, 47, 34), fill=255)
            draw.ellipse((81, 27, 88, 34), fill=255)
            self._frown(draw)

        elif mood == "awake":
            # Excited eyes
            draw.ellipse((29, 10, 58, 39), outline=255, width=3)
            draw.ellipse((70, 10, 99, 39), outline=255, width=3)
            draw.ellipse((40, 19, 49, 30), fill=255)
            draw.ellipse((81, 19, 90, 30), fill=255)
            self._smile(draw)

        else:
            # Gentle eyes and soft smile
            draw.ellipse((32, 17, 56, 38), outline=255, width=2)
            draw.ellipse((72, 17, 96, 38), outline=255, width=2)
            draw.ellipse((42, 24, 47, 30), fill=255)
            draw.ellipse((82, 24, 87, 30), fill=255)
            self._smile(draw)

    # SHARED EXPRESSIONS
    def _sleeping_face(self, draw, personality):
        # Closed eyes
        draw.arc((30, 17, 57, 39), start=180, end=360, fill=255, width=3)
        draw.arc((71, 17, 98, 39), start=180, end=360, fill=255, width=3)

        if personality == "grumpy":
            draw.line((49, 46, 79, 46), fill=255, width=2)
        else:
            draw.ellipse((59, 43, 69, 49), outline=255, width=2)

        draw.text((100, 5), "Z", fill=255)
        draw.text((112, 0), "z", fill=255)

    def _heart(self, draw, x, y, size):
        draw.ellipse((x - size, y - size, x, y), fill=255)
        draw.ellipse((x, y - size, x + size, y), fill=255)
        draw.polygon(
            [(x - size, y - 3), (x + size, y - 3), (x, y + size)],
            fill=255
        )

    def _smile(self, draw):
        draw.arc((42, 32, 86, 58), start=0, end=180, fill=255, width=3)

    def _frown(self, draw):
        draw.arc((42, 40, 86, 62), start=180, end=360, fill=255, width=3)

    def close(self):
        self.device.cleanup()
