import requests


class PexelsClient:

    BASE_URL = "https://api.pexels.com"

    def __init__(
        self,
        api_key: str
    ):

        self.headers = {
            "Authorization": api_key
        }

    def search_images(
        self,
        query: str,
        page: int = 1,
        per_page: int = 10
    ):

        response = requests.get(
            f"{self.BASE_URL}/v1/search",
            headers=self.headers,
            params={
                "query": query,
                "page": page,
                "per_page": per_page,
                "orientation": "portrait"
            },
            timeout=60
        )

        response.raise_for_status()

        return response.json()

    def search_videos(
        self,
        query: str,
        page: int = 1,
        per_page: int = 10
    ):

        response = requests.get(
            f"{self.BASE_URL}/videos/search",
            headers=self.headers,
            params={
                "query": query,
                "page": page,
                "per_page": per_page
            },
            timeout=60
        )

        response.raise_for_status()

        return response.json()