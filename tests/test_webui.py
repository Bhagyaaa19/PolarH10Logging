from polarh10logging.webui import WINDOW_MIN, WINDOW_SIZE, window_geometry


def test_window_fits_a_large_screen_centred():
    g = window_geometry((0, 0, 1920, 1032))
    assert (g["width"], g["height"]) == WINDOW_SIZE
    assert (g["x"], g["y"]) == (320, 116) and not g["maximized"]
    assert g["min_size"] == WINDOW_MIN


def test_small_laptop_screen_starts_maximized_and_inside_the_work_area():
    # 1920x1080 at 150 % scaling: 1280x720 logical, minus a 48 px taskbar
    g = window_geometry((0, 0, 1280, 672))
    assert g["maximized"]
    assert (g["width"], g["height"]) == (1280, 672) and (g["x"], g["y"]) == (0, 0)
    assert g["min_size"][1] <= 672


def test_work_area_offset_by_a_left_or_top_taskbar():
    g = window_geometry((60, 40, 1306, 728))
    assert g["x"] >= 60 and g["y"] >= 40
    assert g["x"] + g["width"] <= 60 + 1306 and g["y"] + g["height"] <= 40 + 728


def test_unknown_screen_uses_defaults():
    g = window_geometry(None)
    assert (g["width"], g["height"]) == WINDOW_SIZE and "x" not in g
