from sentence_transformers import (
    SentenceTransformer,
    util
)


class EmbeddingService:

    def __init__(self):

        self.model = (
            SentenceTransformer(
                "all-MiniLM-L6-v2"
            )
        )

    def extract_terms(
        self,
        text,
        terms,
        top_n=5
    ):

        roteiro_embedding = (
            self.model.encode(
                text,
                convert_to_tensor=True
            )
        )

        term_embeddings = (
            self.model.encode(
                terms,
                convert_to_tensor=True
            )
        )

        scores = (
            util.pytorch_cos_sim(
                roteiro_embedding,
                term_embeddings
            )[0]
        )

        ranked = sorted(
            zip(
                terms,
                scores.tolist()
            ),
            key=lambda x: x[1],
            reverse=True
        )

        return [
            term
            for term, _
            in ranked[:top_n]
        ]