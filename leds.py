from blinkt import set_pixel, show, clear, set_brightness

NUM_LEDS = 8  # Blinkt has 8 LEDs

# Status colors
COLOR_PENDING = (0, 0, 255)  # Blue
COLOR_SUCCESS = (0, 255, 0)  # Green
COLOR_FAILED = (255, 0, 0)  # Red
COLOR_UNKNOWN = (128, 128, 128)  # Gray

def update_blinkt(statuses):
    clear()
    for i, status in enumerate(statuses):
        r, g, b = status_to_color(status)
        set_pixel(i, r, g, b)
    show()

