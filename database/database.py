import sqlite3
from pathlib import Path
from datetime import datetime, timezone


DATABASE_DIR = Path("data")
DATABASE_PATH = DATABASE_DIR / "college.db"


def get_connection():

    DATABASE_DIR.mkdir(
        exist_ok=True
    )

    connection = sqlite3.connect(
        DATABASE_PATH
    )

    connection.execute(
        "PRAGMA foreign_keys = ON"
    )

    return connection


def initialize_database():

    connection = get_connection()


    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            file_name TEXT NOT NULL,
            category TEXT NOT NULL,
            file_path TEXT,
            uploaded_at TEXT NOT NULL
        )
        """
    )


    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_id INTEGER NOT NULL,
            chunk_id INTEGER NOT NULL,
            text TEXT NOT NULL,
            page_number INTEGER,
            page_end INTEGER,
            section_number INTEGER,
            FOREIGN KEY (document_id)
                REFERENCES documents(id)
                ON DELETE CASCADE
        )
        """
    )


    connection.commit()

    connection.close()


def migrate_old_database():

    if not DATABASE_PATH.exists():

        return


    connection = get_connection()


    columns = connection.execute(
        "PRAGMA table_info(documents)"
    ).fetchall()


    column_names = [
        column[1]
        for column in columns
    ]


    # --------------------------------------------------------
    # OLD DATABASE: name -> title/file_name/category
    # --------------------------------------------------------

    if (
        "name" in column_names
        and "title" not in column_names
    ):

        connection.execute(
            """
            ALTER TABLE documents
            ADD COLUMN title TEXT
            """
        )


        connection.execute(
            """
            ALTER TABLE documents
            ADD COLUMN file_name TEXT
            """
        )


        connection.execute(
            """
            ALTER TABLE documents
            ADD COLUMN category TEXT
            """
        )


        connection.execute(
            """
            UPDATE documents
            SET
                title = name,
                file_name = name,
                category = 'General'
            WHERE title IS NULL
            """
        )


        connection.commit()


    # --------------------------------------------------------
    # ADD FILE PATH TO EXISTING DATABASE
    # --------------------------------------------------------

    columns = connection.execute(
        "PRAGMA table_info(documents)"
    ).fetchall()


    column_names = [
        column[1]
        for column in columns
    ]


    if "file_path" not in column_names:

        connection.execute(
            """
            ALTER TABLE documents
            ADD COLUMN file_path TEXT
            """
        )


        connection.commit()


    connection.close()


def setup_database():

    if DATABASE_PATH.exists():

        migrate_old_database()

    else:

        initialize_database()


    initialize_database()


def save_document(
    title,
    file_name,
    category,
    chunks,
    file_path=None
):

    setup_database()


    connection = get_connection()


    uploaded_at = datetime.now(
        timezone.utc
    ).isoformat()


    cursor = connection.execute(
        """
        INSERT INTO documents (
            title,
            file_name,
            category,
            file_path,
            uploaded_at
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            title,
            file_name,
            category,
            file_path,
            uploaded_at
        )
    )


    document_id = cursor.lastrowid


    for chunk in chunks:

        connection.execute(
            """
            INSERT INTO chunks (
                document_id,
                chunk_id,
                text,
                page_number,
                page_end,
                section_number
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                document_id,
                chunk["chunk_id"],
                chunk["text"],
                chunk["page_number"],
                chunk["page_end"],
                chunk["section_number"]
            )
        )


    connection.commit()

    connection.close()


    return document_id


def get_documents():

    setup_database()


    connection = get_connection()


    documents = connection.execute(
        """
        SELECT
            d.id,
            d.title,
            d.file_name,
            d.category,
            d.file_path,
            d.uploaded_at,
            COUNT(c.id) AS chunk_count
        FROM documents d
        LEFT JOIN chunks c
            ON d.id = c.document_id
        GROUP BY d.id
        ORDER BY d.id DESC
        """
    ).fetchall()


    connection.close()


    return documents


def get_document_chunks(
    document_id
):

    setup_database()


    connection = get_connection()


    chunks = connection.execute(
        """
        SELECT
            chunk_id,
            text,
            page_number,
            page_end,
            section_number
        FROM chunks
        WHERE document_id = ?
        ORDER BY chunk_id
        """,
        (document_id,)
    ).fetchall()


    connection.close()


    return chunks


def get_document_file_path(
    document_id
):

    setup_database()


    connection = get_connection()


    result = connection.execute(
        """
        SELECT file_path
        FROM documents
        WHERE id = ?
        """,
        (document_id,)
    ).fetchone()


    connection.close()


    if result is None:

        return None


    return result[0]


def delete_document(
    document_id
):

    setup_database()


    connection = get_connection()


    result = connection.execute(
        """
        SELECT file_path
        FROM documents
        WHERE id = ?
        """,
        (document_id,)
    ).fetchone()


    file_path = None


    if result is not None:

        file_path = result[0]


    connection.execute(
        """
        DELETE FROM documents
        WHERE id = ?
        """,
        (document_id,)
    )


    connection.commit()

    connection.close()


    # --------------------------------------------------------
    # DELETE ORIGINAL PDF
    # --------------------------------------------------------

    if file_path:

        pdf_path = Path(
            file_path
        )


        if pdf_path.exists():

            try:

                pdf_path.unlink()

            except OSError:

                pass