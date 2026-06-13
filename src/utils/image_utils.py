from PIL import Image


def resize_image(
    image_path: str,
    width: int = 1080,
    height: int = 1920
):

    image = Image.open(
        image_path
    ).convert(
        "RGB"
    )

    image = image.resize(
        (width, height),
        Image.LANCZOS
    )

    image.save(
        image_path,
        quality=95
    )


def aspect_ratio_is_valid(
    width: int,
    height: int,
    target_ratio: float = 16 / 9,
    tolerance: float = 0.5
):

    ratio = height / width

    return (
        target_ratio * (1 - tolerance)
        <= ratio
        <= target_ratio * (1 + tolerance)
    )