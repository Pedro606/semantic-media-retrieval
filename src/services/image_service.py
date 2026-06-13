import requests

from pathlib import Path

from src.utils.image_utils import (
    resize_image
)


class ImageService:

    def download_image(
        self,
        image_url: str,
        output_path: str
    ):

        response = requests.get(
            image_url,
            timeout=60
        )

        response.raise_for_status()

        Path(
            output_path
        ).write_bytes(
            response.content
        )

        resize_image(
            output_path
        )