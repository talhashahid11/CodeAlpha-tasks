from sklearn.feature_extraction.text import (
    TfidfVectorizer
)

from sklearn.metrics.pairwise import (
    cosine_similarity
)

from utils.preprocess import (
    clean_text
)


def get_response(
        user_input,
        faqs
):

    questions = [
        clean_text(
            faq["question"]
        )
        for faq in faqs
    ]

    vectorizer = (
        TfidfVectorizer()
    )

    vectors = (
        vectorizer.fit_transform(
            questions
        )
    )

    user_vector = (
        vectorizer.transform(
            [clean_text(
                user_input
            )]
        )
    )

    scores = (
        cosine_similarity(
            user_vector,
            vectors
        )
    )

    best = scores.argmax()

    confidence = (
        scores[0][best]
    )

    if confidence < 0.20:

        return (
            "Sorry, I couldn't understand your question.",
            confidence
        )

    return (
        faqs[best]["answer"],
        confidence
    )