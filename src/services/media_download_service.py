from pathlib import Path

from src.utils.image_utils import (
    aspect_ratio_is_valid
)

from src.services.content_filter_service import (
    ContentFilterService
)

from src.config.finance_terms import (
    FALLBACK_TERMS
)


class MediaDownloadService:

    def __init__(
        self,
        pexels_client,
        image_service,
        video_service,
        history_repository,
        output_folder,
        max_media_items=5
    ):

        self.pexels_client = (
            pexels_client
        )

        self.image_service = (
            image_service
        )

        self.video_service = (
            video_service
        )

        self.history_repository = (
            history_repository
        )

        self.output_folder = (
            Path(output_folder)
        )

        self.max_media_items = (
            max_media_items
        )

        self.output_folder.mkdir(
            parents=True,
            exist_ok=True
        )

    def download_media(
        self,
        search_terms
    ):

        history = (
            self.history_repository
            .load()
        )

        downloaded_ids = []

        total_downloaded = 0

        for term in search_terms:

            if (
                total_downloaded
                >= self.max_media_items
            ):
                break

            total_downloaded += (
                self._download_videos(
                    term,
                    history,
                    downloaded_ids
                )
            )

            if (
                total_downloaded
                >= self.max_media_items
            ):
                break

            total_downloaded += (
                self._download_images(
                    term,
                    history,
                    downloaded_ids
                )
            )

        if (
            total_downloaded
            < self.max_media_items
        ):

            for term in FALLBACK_TERMS:

                if (
                    total_downloaded
                    >= self.max_media_items
                ):
                    break

                total_downloaded += (
                    self._download_videos(
                        term,
                        history,
                        downloaded_ids
                    )
                )

                if (
                    total_downloaded
                    >= self.max_media_items
                ):
                    break

                total_downloaded += (
                    self._download_images(
                        term,
                        history,
                        downloaded_ids
                    )
                )

        history.update(
            downloaded_ids
        )

        self.history_repository.save(
            history
        )

        return total_downloaded

    def _download_images(
        self,
        term,
        history,
        downloaded_ids
    ):

        downloaded = 0

        results = (
            self.pexels_client
            .search_images(
                term,
                per_page=10
            )
        )

        for image in (
            results.get(
                "photos",
                []
            )
        ):

            image_id = str(
                image["id"]
            )

            if image_id in history:
                continue

            if not (
                ContentFilterService
                .image_is_relevant(
                    image
                )
            ):
                continue

            width = image.get(
                "width",
                0
            )

            height = image.get(
                "height",
                0
            )

            if not (
                aspect_ratio_is_valid(
                    width,
                    height
                )
            ):
                continue

            file_path = (
                self.output_folder
                /
                f"{term}_{image_id}.jpg"
            )

            self.image_service.download_image(
                image["src"]["original"],
                str(file_path)
            )

            downloaded_ids.append(
                image_id
            )

            downloaded += 1

            break

        return downloaded

    def _download_videos(
        self,
        term,
        history,
        downloaded_ids
    ):

        downloaded = 0

        results = (
            self.pexels_client
            .search_videos(
                term,
                per_page=10
            )
        )

        for video in (
            results.get(
                "videos",
                []
            )
        ):

            video_id = str(
                video["id"]
            )

            if video_id in history:
                continue

            if not (
                ContentFilterService
                .video_is_relevant(
                    video
                )
            ):
                continue

            best_video = None

            for video_file in (
                video.get(
                    "video_files",
                    []
                )
            ):

                width = (
                    video_file.get(
                        "width",
                        0
                    )
                )

                height = (
                    video_file.get(
                        "height",
                        0
                    )
                )

                if not (
                    aspect_ratio_is_valid(
                        width,
                        height
                    )
                ):
                    continue

                if (
                    best_video is None
                    or
                    height >
                    best_video["height"]
                ):
                    best_video = (
                        video_file
                    )

            if best_video is None:
                continue

            file_path = (
                self.output_folder
                /
                f"{term}_{video_id}.mp4"
            )

            self.video_service.download_video(
                best_video["link"],
                str(file_path)
            )

            downloaded_ids.append(
                video_id
            )

            downloaded += 1

            break

        return downloaded