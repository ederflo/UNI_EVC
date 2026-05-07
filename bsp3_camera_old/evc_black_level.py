# Copyright TU Wien (2022) - EVC: Task3
# Computer Vision Lab
# Institute of Computer Graphics and Algorithms

from typing import Tuple

import numpy as np
from PIL import Image
from PIL.TiffTags import TAGS


def evc_read_file_info(filename: str) -> Tuple[int, Tuple]:
    """evc_read_file_info extracts the black level (blackLevel) and the neutral
       white value (asShotNeutral) from the image file specified by filename.
    
      INPUT
      filename      ... filename of the image
    
      OUTPUT
      blackLevel    ... black level, which is stored in the image infos (pay attention to the typehint -> it should be an integer!)
      asShotNeutral ... neutral white value, which is stored in the image"""

    ### STUDENT CODE
    #TODO:  Implement this function.
    #HINT: 	'PIL.TiffTags.TAGS' might be useful.
    img = Image.open(filename)
    meta_dict = {TAGS[key] : img.tag[key] for key in img.tag_v2 }
    blackLevel = int(meta_dict.get('BlackLevel')[0])
    asShotNeutral = meta_dict.get('AsShotNeutral')

    ### END STUDENT CODE
    
    
    return blackLevel, asShotNeutral
    
def evc_transform_colors(input_image: np.ndarray, blackLevel: float) -> np.ndarray:
    """evc_transform_colors adjusts the contrast such that black (blackLevel and
    values below) becomes 0 and white becomes 1.
    The white value of the input image is 65535.
    
      INPUT
      input_image   ... input image
      blackLevel    ... black level of the input image
    
      OUTPUT
      result        ... image in double format where all values are
                        transformed from the interval [blackLevel, 65535]
                        to [0, 1]. All values below the black level have to
                        be 0."""

    ### STUDENT CODE
    #TODO:  Implement this function.
    
    image_float = input_image.astype(np.float64)
    shifted = image_float - blackLevel
    shifted_clipped = np.clip(shifted, 0, None)
    # Normiere die Werte linear von [0, 65535 - blackLevel] auf [0, 1]
    result = shifted_clipped / (65535 - blackLevel)

    ### END STUDENT CODE
    
    
    return result
