import numpy as np
from PIL import Image
filename_israel = "images/israel_flag.png"
filename_france = "images/france_flag.png"
filename_germany = "images/germany_flag.png"
filename_italy = "images/italy_flag.png"
filename_japan = "images/japan_flag.png"
filename_spain = "images/spain_flag.png"

israel = Image.open(filename_israel)
france = Image.open(filename_france)
germany = Image.open(filename_germany)
italy = Image.open(filename_italy)
japan = Image.open(filename_japan)
spain = Image.open(filename_spain)

israel_rgb = israel.convert('RGB')
israel_array = np.asanyarray(israel_rgb, dtype=np.int16)


def analyze_flag(image):
    image_rgb = image.convert('RGB')
    image_array = np.asanyarray(image_rgb, dtype=np.int16)
    height, width, _ = image_array.shape
    average_red = np.mean(image_array[:, :, 0])
    average_green = np.mean(image_array[:, :, 1])
    average_blue = np.mean(image_array[:, :, 2])
    red_mask = (image_array[:, :, 0] > image_array[:, :, 1] +
                30) & (image_array[:, :, 0] > image_array[:, :, 2] + 30)
    green_mask = (image_array[:, :, 1] > image_array[:, :, 0] +
                  30) & (image_array[:, :, 1] > image_array[:, :, 2] + 30)
    blue_mask = (image_array[:, :, 2] > image_array[:, :, 0] +
                 30) & (image_array[:, :, 2] > image_array[:, :, 1] + 30)
    red_count = np.sum(red_mask)
    green_count = np.sum(green_mask)
    blue_count = np.sum(blue_mask)
    percentage_of_red = (red_count / (width*height)) * 100
    percentage_of_green = (green_count / (width*height)) * 100
    percentage_of_blue = (blue_count / (width*height)) * 100
    white_pixels = np.sum((image_array[:, :, 0] > 200) & (image_array[:, :, 1] > 200) & (image_array[:, :, 2] > 200))
    percentage_of_white = (white_pixels / (width*height)) * 100
    return [percentage_of_red, percentage_of_green, percentage_of_blue, percentage_of_white]


print(f"Israel: {analyze_flag(israel)}")
print("")
print(f"France: {analyze_flag(france)}")
print("")
print(f"Germany: {analyze_flag(germany)}")
print("")
print(f"Italy: {analyze_flag(italy)}")
print("")
print(f"Japan: {analyze_flag(japan)}")
print("")
print(f"Spain: {analyze_flag(spain)}")
