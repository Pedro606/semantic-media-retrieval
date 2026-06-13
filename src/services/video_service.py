import requests

from pathlib import Path


class VideoService:

    def download_video(
        self,
        video_url: str,
        output_path: str
    ):

        response = requests.get(
            video_url,
            timeout=120
        )

        response.raise_for_status()

        Path(
            output_path
        ).write_bytes(
            response.content
        )