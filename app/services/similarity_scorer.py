from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity_score(resume_text: str, jd_text: str) -> float:
    documents=[resume_text,jd_text]

    vectorizer=TfidfVectorizer(
        stop_words="english",
        lowercase=True
    )

    tfidf_matrix=vectorizer.fit_transform(documents)

    similarity=cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    score=similarity*100
    return round(score,2)
