from pathlib import Path


class MediaRetrievalService:

    def __init__(
        self,
        embedding_service,
        pexels_client,
        history_repository
    ):

        self.embedding_service = (
            embedding_service
        )

        self.pexels_client = (
            pexels_client
        )

        self.history_repository = (
            history_repository
        )

    def get_relevant_terms(
        self,
        script,
        terms
    ):

        return (
            self.embedding_service
            .extract_terms(
                script,
                terms
            )
        )

    def load_script(
        self,
        path
    ):

        return Path(path).read_text(
            encoding="utf-8"
        )