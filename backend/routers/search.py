
import re
import unicodedata

from functools import lru_cache
from typing import Literal

from fastapi import APIRouter, Query, HTTPException
from sentence_transformers import SentenceTransformer

from backend.config import EMBEDDING_MODEL

from backend.database.connections import (
    pinecone_index,
    mongo_db
)

router = APIRouter(tags=["Semantic Search"])

db = mongo_db


@lru_cache(maxsize=1)
def get_model():

    return SentenceTransformer(
        EMBEDDING_MODEL,
        device="cpu"
    )


# 1. Arabic and English Normalization

def normalize(text):

    text = unicodedata.normalize(
        "NFKC", str(text or "")
    ).lower()

    text = re.sub(
        r"[\u064B-\u065F\u0670\u0640]",
        "",
        text
    )

    text = text.translate(str.maketrans({
        "أ": "ا",
        "إ": "ا",
        "آ": "ا",
        "ى": "ي",
        "ة": "ه"
    }))

    text = re.sub(r"[^\w\s]", " ", text)

    return " ".join(text.split())


def values(value):

    if isinstance(value, str):
        return [value]

    if isinstance(value, dict):
        return [
            text
            for item in value.values()
            for text in values(item)
        ]

    if isinstance(value, list):
        return [
            text
            for item in value
            for text in values(item)
        ]

    return []


def contains(text, phrase):

    text = normalize(text)
    phrase = normalize(phrase)

    return bool(phrase) and (
        f" {phrase} " in f" {text} "
    )


# 2. Search Aliases

CITY_ALIASES = {

    "C001": ["الخليل", "Hebron", "Al Khalil"],
    "C002": ["بيت لحم", "Bethlehem"],
    "C003": ["أريحا", "Jericho"],
    "C004": ["نابلس", "Nablus"],
    "C005": ["القدس", "Jerusalem", "Al Quds"],
    "C006": ["رام الله", "Ramallah"],
    "C007": ["جنين", "Jenin"],
    "C008": ["طولكرم", "Tulkarm"],
    "C009": ["قلقيلية", "Qalqilya"],
    "C010": ["سلفيت", "Salfit"],
    "C011": ["طوباس", "Tubas"],
    "C012": ["غزة", "Gaza City", "مدينة غزة"],
    "C013": ["جباليا", "Jabalia"],
    "C014": ["دير البلح", "Deir al-Balah"],
    "C015": ["خان يونس", "Khan Yunis"],
    "C016": ["رفح", "Rafah"]

}


SITE_ALIASES = {

    "S002": [
        "الحرم الإبراهيمي",
        "المسجد الإبراهيمي"
    ],

    "S003": [
        "كنيسة المهد",
        "Nativity Church"
    ],

    "S005": [
        "أريحا القديمة",
        "تل السلطان"
    ],

    "S006": [
        "قصر هشام",
        "Hisham's Palace"
    ],

    "S010": [
        "قبة الصخرة",
        "Dome of the Rock"
    ],

    "S011": [
        "المصلى القبلي",
        "Qibli Mosque"
    ],

    "S012": [
        "كنيسة القيامة",
        "Holy Sepulchre"
    ]

}


CATEGORIES = {

    "Historical": [
        "historical", "historic",
        "تاريخي", "تاريخية"
    ],

    "Religious": [
        "religious", "ديني", "دينية"
    ],

    "Archaeological": [
        "archaeological", "archaeology",
        "أثري", "أثرية", "آثار"
    ],

    "Cultural": [
        "cultural", "ثقافي", "ثقافية"
    ]

}


STOP_WORDS = {

    "i", "want", "to", "visit", "the",
    "in", "of", "and", "a", "an",
    "places", "place", "sites", "site",

    "اريد", "بدي", "ابحث", "عن",
    "في", "من", "الي", "على",
    "زياره", "اماكن", "مكان",
    "مواقع", "موقع", "معالم"

}


def keywords(text):

    result = set()

    for word in normalize(text).split():

        if word in STOP_WORDS:
            continue

        if word.startswith("ال") and len(word) > 4:

            word = word[2:]

        if len(word) > 1:

            result.add(word)

    return result


def names_of(document):

    names = []

    for field in [
        "name", "name_en", "name_ar", "title"
    ]:

        names.extend(
            values(document.get(field))
        )

    names.extend(
        SITE_ALIASES.get(document["_id"], [])
    )

    return names


# 3. Main Search API

@router.get("/search")
def semantic_search(

    q: str = Query(min_length=2, max_length=500),

    search_type: Literal[
        "sites", "reviews"
    ] = "sites",

    city_id: str | None = None,

    top_k: int = Query(default=5, ge=1, le=20)

):

    q = q.strip()

    normalized_query = normalize(q)

    if len(normalized_query) < 2:

        raise HTTPException(
            400, "Search query is too short"
        )

    if city_id and search_type == "reviews":

        raise HTTPException(
            400,
            "City filter is supported for sites only"
        )

    cities = {
        city["_id"]: city
        for city in db.cities.find()
    }

    detected_cities = set()
    detected_categories = set()

    exact_ids = set()

    search_mode = "hybrid"


    # 4. Find Exact Site Names First

    if search_type == "sites":

        query = {}

        if city_id:
            query["city_id"] = city_id

        documents = list(db.sites.find(query))

        exact_documents = [

            document

            for document in documents

            if any(

                normalize(name) == normalized_query

                for name in names_of(document)

            )
        ]

        if exact_documents:

            documents = exact_documents

            exact_ids = {
                doc["_id"]
                for doc in documents
            }

            search_mode = "exact"

        else:

            # Match Complete Site Names Inside Sentences

            phrase_documents = [

                document

                for document in documents

                if any(

                    contains(q, name)

                    for name in names_of(document)

                )

            ]

            if phrase_documents:

                documents = phrase_documents

                search_mode = "site_name"

            else:

                # 5. Detect Cities

                for cid, city in cities.items():

                    aliases = (
                        CITY_ALIASES.get(cid, [])
                        + names_of(city)
                    )

                    if any(
                        contains(q, name)
                        for name in aliases
                    ):

                        detected_cities.add(cid)

                if city_id:
                    detected_cities = {city_id}

                # Detect Categories

                for category, aliases in CATEGORIES.items():

                    if any(
                        contains(q, alias)
                        for alias in aliases
                    ):

                        detected_categories.add(category)

                if detected_cities:

                    query["city_id"] = {
                        "$in": sorted(detected_cities)
                    }

                if detected_categories:

                    query["category"] = {
                        "$in": sorted(detected_categories)
                    }

                documents = list(
                    db.sites.find(query)
                )

                if detected_cities or detected_categories:

                    search_mode = "filtered"

    else:

        documents = list(db.reviews.find())


    # 6. Semantic Search Using Pinecone

    namespace = (
        "heritage-sites"
        if search_type == "sites"
        else "visitor-reviews"
    )

    semantic_scores = {}

    if documents:

        vector = get_model().encode(
            q,
            normalize_embeddings=True
        ).tolist()

        params = {

            "namespace": namespace,

            "vector": vector,

            "top_k": max(25, top_k * 3),

            "include_metadata": True

        }

        if detected_cities:

            params["filter"] = {

                "city_id": {
                    "$in": sorted(detected_cities)
                }

            }

        result = pinecone_index.query(**params)

        semantic_scores = {
            match.id: float(match.score)
            for match in result.matches
        }


    # 7. Hybrid Ranking

    query_words = keywords(q)

    matches = []

    for document in documents:

        document_id = document["_id"]

        names = names_of(document)

        city_text = ""

        if search_type == "sites":

            cid = document.get("city_id")

            city_text = " ".join(

                CITY_ALIASES.get(cid, [])

                + names_of(
                    cities.get(cid, {"_id": cid})
                )

            )

        description = []

        for field in [

            "description",
            "description_en",
            "description_ar",
            "comment",
            "category"

        ]:

            description.extend(
                values(document.get(field))
            )

        full_text = " ".join(

            names + description + [city_text]

        )

        document_words = keywords(full_text)

        name_words = keywords(" ".join(names))

        coverage = (

            len(query_words & document_words)
            / len(query_words)

            if query_words else 0

        )

        name_coverage = (

            len(query_words & name_words)
            / len(query_words)

            if query_words else 0

        )

        semantic = semantic_scores.get(
            document_id, 0
        )

        hybrid_score = (

            0.50 * max(0, min(1, semantic))

            + 0.30 * coverage

            + 0.20 * name_coverage

        )

        if search_mode == "hybrid":

            if coverage == 0 and semantic < 0.45:

                continue

        matches.append({

            "id": document_id,

            "score": round(semantic, 4),

            "hybrid_score": round(hybrid_score, 4),

            "exact_match": document_id in exact_ids,

            "data": document

        })


    # 8. Return Relevant Results Only

    matches.sort(

        key=lambda item: (
            -item["hybrid_score"],
            item["id"]
        )

    )

    matches = matches[:top_k]

    return {

        "query": q,

        "search_type": search_type,

        "search_mode": search_mode,

        "source": "MongoDB + Pinecone Hybrid Search",

        "detected_cities": sorted(detected_cities),

        "detected_categories": sorted(
            detected_categories
        ),

        "total": len(matches),

        "results": matches

    }
