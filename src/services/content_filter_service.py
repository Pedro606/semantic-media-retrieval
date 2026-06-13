from src.config.allowed_keywords import (
    ALLOWED_KEYWORDS
)

from src.config.blocked_keywords import (
    BLOCKED_KEYWORDS
)


class ContentFilterService:

    @staticmethod
    def is_allowed_content(
        text: str
    ) -> bool:

        content = text.lower()

        if any(
            blocked in content
            for blocked in BLOCKED_KEYWORDS
        ):
            return False

        return any(
            allowed in content
            for allowed in ALLOWED_KEYWORDS
        )

    @staticmethod
    def image_is_relevant(
        image: dict
    ) -> bool:

        content = (
            f"{image.get('alt', '')} "
            f"{image.get('url', '')}"
        )

        return (
            ContentFilterService
            .is_allowed_content(
                content
            )
        )

    @staticmethod
    def video_is_relevant(
        video: dict
    ) -> bool:

        content = (
            f"{video.get('url', '')}"
        )

        return (
            ContentFilterService
            .is_allowed_content(
                content
            )
        )