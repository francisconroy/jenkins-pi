from blinkt import set_pixel, show, clear, set_brightness, NUM_PIXELS

set_brightness(0.1)  # Set brightness to 10%

def update_blinkt(colours: list[tuple[int, int, int]]):
    colours = colours[:NUM_PIXELS]
    clear()
    for i, status in enumerate(colours):
        set_pixel(i, *status)
    show()

