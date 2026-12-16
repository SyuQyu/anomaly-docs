from PIL import Image, ImageDraw

SCALE = 4
SIZE = 96
RADIUS = 24
BORDER = 3
FILL = (21, 21, 21, 240)
EDGE = (44, 44, 44, 255)


def main():
    big = SIZE * SCALE
    image = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((0, 0, big - 1, big - 1), RADIUS * SCALE, fill=EDGE)
    inset = BORDER * SCALE
    draw.rounded_rectangle((inset, inset, big - 1 - inset, big - 1 - inset), (RADIUS - BORDER) * SCALE, fill=FILL)
    image.resize((SIZE, SIZE), Image.LANCZOS).save("panel_slice.png")


if __name__ == "__main__":
    main()
