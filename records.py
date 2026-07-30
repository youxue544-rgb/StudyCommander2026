from database import connect

def add_record(subject, minutes):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO records(subject, minutes) VALUES (?, ?)",
        (subject, minutes)
    )

    conn.commit()
    conn.close()

def get_records():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT subject, minutes FROM records")

    data = cursor.fetchall()

    conn.close()

    return data
from database import connect

def update_record(old_subject, old_minutes, new_subject, new_minutes):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE records
        SET subject = ?, minutes = ?
        WHERE subject = ? AND minutes = ?
    """, (new_subject, new_minutes, old_subject, old_minutes))

    conn.commit()
    conn.close()


def delete_record(subject, minutes):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM records
        WHERE subject = ? AND minutes = ?
    """, (subject, minutes))

    conn.commit()
    conn.close()