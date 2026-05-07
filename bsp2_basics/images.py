import numpy as np
import scipy.ndimage
from PIL import Image

import utils


def read_img(inp:str) -> Image.Image:
    """
        Returns a PIL Image given by its input path.
    """
    img =  Image.open(inp)
    return img

def convert(img:Image.Image) -> np.ndarray:
    """
        Converts a PIL image [0,255] to a numpy array [0,1].
    """
    ### STUDENT CODE
    # TODO: Implement this function.

    out = np.array(img) / 255

    ### END STUDENT CODE
    return out

def switch_channels(img:np.ndarray) -> np.ndarray:
    """
        Swaps the red and green channel of a RGB image given by a numpy array.
    """
    ### STUDENT CODE
    # TODO: Implement this function.

    out = img.copy()
    out[..., 0], out[..., 1] = img[..., 1], img[..., 0]

    ### END STUDENT CODE

    return out

def image_mark_green(img:np.ndarray) -> np.ndarray:
    """
        returns a numpy-array (HxW) with 1 where the green channel of the input image is greater or equal than 0.7, otherwise zero.
    """
    ### STUDENT CODE
    # TODO: Implement this function.

    green_channel = img[..., 1]
    mask = np.where(green_channel >= 0.7, 1, 0)

    ### END STUDENT CODE

    return mask


def image_masked(img:np.ndarray, mask:np.ndarray) -> np.ndarray:
    """
        sets the pixels of the input image to zero where the mask is 1.
    """
    ### STUDENT CODE
    # TODO: Implement this function.

    out = img.copy()
    out[mask == 1] = 0

    ### END STUDENT CODE

    return out

def grayscale(img:np.ndarray) -> np.ndarray:
    """
        Returns a grayscale image of the input. Use utils.rgb2gray().
    """
    ### STUDENT CODE
    # TODO: Implement this function.

    out = utils.rgb2gray(img)

    ### END STUDENT CODE

    return out

def cut_and_reshape(img_gray:np.ndarray) -> np.ndarray:
    """
        Cuts the image in half (x-dim) and stacks it together in y-dim.
    """
    ### STUDENT CODE
    # TODO: Implement this function.

    width = img_gray.shape[1]
    left = img_gray[:, width//2:]    # : = alle Zeilen des Bildes, W//2 = Ganzzahl Divison
    right = img_gray[:, :width//2]
    out = np.vstack((left, right))

    ### END STUDENT CODE

    return out

def filter_image(img:np.ndarray) -> np.ndarray:
    """
        filters the image with the gaussian kernel given below. 
    """
    gaussian = utils.gauss_filter(5, 2)

    ### STUDENT CODE
    # TODO: Implement this function.

    height = img.shape[0]
    width = img.shape[1]
    out = np.zeros(img.shape)

    for h in range(height):
        for w in range(width):
            calculatedPixel = np.zeros(3)
            for i in range(-2, 3):
                for j in range(-2, 3):
                    if (0 <= i + h < height and 0 <= j + w < width):
                        pixel = img[i + h, j + w]
                    else:
                        pixel = np.zeros(3)
                    calculatedPixel += gaussian[i + 2, j + 2] * pixel
            out[h, w] = calculatedPixel

    ### END STUDENT CODE

    return out

def horizontal_edges(img:np.ndarray) -> np.ndarray:
    """
        Defines a sobel kernel to extract horizontal edges and convolves the image with it.
    """
    ### STUDENT CODE
    # TODO: Implement this function.

    GHorizontal = np.array([
        [ 1,  2,  1],
        [ 0,  0,  0],
        [-1, -2, -1]
    ])

    out = scipy.ndimage.correlate(img, GHorizontal, mode='constant', cval=0.0) # cval = 0: Pixel außerhalb der Bildgrenzen bekommen den Wert 0

    ### END STUDENT CODE

    return out
