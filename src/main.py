from src.settings import (
    INPUT_SCRIPT,
    HISTORY_FILE,
    PEXELS_API_KEY,
    OUTPUT_FOLDER,
    MAX_MEDIA_ITEMS
)

from src.clients.pexels_client import (
    PexelsClient
)

from src.services.embedding_service import (
    EmbeddingService
)

from src.services.media_retrieval_service import (
    MediaRetrievalService
)

from src.services.media_download_service import (
    MediaDownloadService
)

from src.services.image_service import (
    ImageService
)

from src.services.video_service import (
    VideoService
)

from src.repositories.history_repository import (
    HistoryRepository
)

from src.config.finance_terms import (
    TERMS_PRIORITARIOS
)


def main():

    embedding_service = (
        EmbeddingService()
    )

    pexels_client = (
        PexelsClient(
            PEXELS_API_KEY
        )
    )

    history_repository = (
        HistoryRepository(
            HISTORY_FILE
        )
    )

    image_service = (
        ImageService()
    )

    video_service = (
        VideoService()
    )

    retrieval_service = (
        MediaRetrievalService(
            embedding_service,
            pexels_client,
            history_repository
        )
    )

    media_download_service = (
        MediaDownloadService(
            pexels_client=pexels_client,
            image_service=image_service,
            video_service=video_service,
            history_repository=history_repository,
            output_folder=OUTPUT_FOLDER,
            max_media_items=MAX_MEDIA_ITEMS
        )
    )

    script = (
        retrieval_service.load_script(
            INPUT_SCRIPT
        )
    )

    terms = (
        retrieval_service.get_relevant_terms(
            script,
            TERMS_PRIORITARIOS
        )
    )

    print("\nRelevant Terms:")

    for term in terms:

        print(f"- {term}")

    total_downloaded = (
        media_download_service.download_media(
            terms
        )
    )

    print(
        f"\nTotal media files downloaded: "
        f"{total_downloaded}"
    )


if __name__ == "__main__":
    main()