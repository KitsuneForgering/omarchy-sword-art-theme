"""Map source artwork positions to a center-cropped output frame."""


def crop_window(source, target):
    """Return the visible source rectangle as normalized left, top, width, height."""
    source_width, source_height = source
    target_width, target_height = target
    if min(source_width, source_height, target_width, target_height) <= 0:
        raise ValueError("image dimensions must be positive")

    if source_width * target_height > target_width * source_height:
        width = target_width * source_height / (target_height * source_width)
        return ((1.0 - width) / 2.0, 0.0, width, 1.0)
    if source_width * target_height < target_width * source_height:
        height = source_width * target_height / (source_height * target_width)
        return (0.0, (1.0 - height) / 2.0, 1.0, height)
    return (0.0, 0.0, 1.0, 1.0)


def project_point(x, y, width, height, window):
    """Map coordinates from a full-frame canvas into its cropped viewport."""
    left, top, visible_width, visible_height = window
    return ((x - left * width) / visible_width,
            (y - top * height) / visible_height)


def project_box(box, width, height, window):
    """Map both corners of an ellipse or rectangle into the viewport."""
    x1, y1 = project_point(box[0], box[1], width, height, window)
    x2, y2 = project_point(box[2], box[3], width, height, window)
    return (x1, y1, x2, y2)
