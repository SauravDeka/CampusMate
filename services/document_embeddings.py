from pathlib import Path
import pickle

from sentence_transformers import SentenceTransformer

from database.database import get_connection


MODEL_NAME = "all-MiniLM-L6-v2"

INDEX_PATH = Path(
    "data/document_embeddings.pkl"
)


def load_model():
    return SentenceTransformer(
        MODEL_NAME
    )


def get_all_chunk_rows():

    connection = get_connection()

    rows = connection.execute(
        """
        SELECT
            c.id,
            c.document_id,
            c.chunk_id,
            c.text,
            c.page_number,
            c.page_end,
            c.section_number,
            d.title,
            d.file_name
        FROM chunks c
        JOIN documents d
            ON c.document_id = d.id
        ORDER BY c.id
        """
    ).fetchall()

    connection.close()

    return rows


def save_embedding_index(
    rows,
    embeddings
):

    INDEX_PATH.parent.mkdir(
        exist_ok=True
    )

    index_data = {
        "model_name": MODEL_NAME,
        "rows": rows,
        "embeddings": embeddings
    }

    with open(
        INDEX_PATH,
        "wb"
    ) as file:

        pickle.dump(
            index_data,
            file
        )


def load_embedding_index():

    if not INDEX_PATH.exists():

        return None

    try:

        with open(
            INDEX_PATH,
            "rb"
        ) as file:

            return pickle.load(
                file
            )

    except Exception:

        return None


def build_embedding_index():

    rows = get_all_chunk_rows()

    if not rows:

        if INDEX_PATH.exists():
            INDEX_PATH.unlink()

        return 0


    texts = [
        row[3]
        for row in rows
    ]


    model = load_model()


    embeddings = model.encode(
        texts,
        normalize_embeddings=True
    )


    save_embedding_index(
        rows,
        embeddings
    )


    return len(rows)


def is_index_in_sync():

    rows = get_all_chunk_rows()

    index_data = load_embedding_index()


    if not rows:

        return index_data is None


    if index_data is None:

        return False


    indexed_rows = index_data.get(
        "rows",
        []
    )


    indexed_embeddings = index_data.get(
        "embeddings",
        []
    )


    database_ids = [
        row[0]
        for row in rows
    ]


    indexed_ids = [
        row[0]
        for row in indexed_rows
    ]


    if database_ids != indexed_ids:

        return False


    if len(indexed_embeddings) != len(
        indexed_rows
    ):

        return False


    return True


def sync_embedding_index():

    if is_index_in_sync():

        index_data = load_embedding_index()

        if index_data is None:
            return 0

        return len(
            index_data["rows"]
        )


    return build_embedding_index()