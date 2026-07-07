import math
def generate_anchors(feature_size, image_size, scales, aspect_ratios):
    """
    Generate anchor boxes for object detection.
    """
    res_mat= []
    stride = image_size/feature_size
    for i in range(0,feature_size):        
        cy = (i+0.5)*stride
        for j in range(0,feature_size):
            cx = (j+0.5)*stride
            for scale in scales:
                for ratio in aspect_ratios:
                    w=scale * math.sqrt(ratio)
                    h=scale/(math.sqrt(ratio))
                    res_mat.append([cx-w/2,cy-h/2,cx+w/2,cy+h/2])
            

    return res_mat


