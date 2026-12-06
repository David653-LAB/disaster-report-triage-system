import sqlite3


def create_database():
    connection= sqlite3.connect("data/reports.db")

    connection.execute("""
    CREATE TABLE IF NOT EXISTS reports (
        report_id INTEGER PRIMARY KEY AUTOINCREMENT,
        description TEXT NOT NULL,
        location TEXT NOT NULL,
        category TEXT NOT NULL,
        suggested_urgency TEXT,
        urgency TEXT NOT NULL,
        status TEXT NOT NULL
    )
    
    """)

    connection.execute("""
    CREATE TABLE IF NOT EXISTS handoffs(
        handoff_id INTEGER PRIMARY KEY AUTOINCREMENT,
        report_id INTEGER NOT NULL,
        handoff_status TEXT NOT NULL,
        FOREIGN KEY(report_id) REFERENCES reports(report_id)
    )
    """)


    columns=[column[1] for column in connection.execute(
            "PRAGMA table_info(reports)"
            ).fetchall()]
    if "suggested_urgency" not in columns:
         connection.execute(
            "ALTER TABLE reports ADD COLUMN suggested_urgency TEXT"
         )

    if "reviewed_urgency" not in columns:
              connection.execute(
                "ALTER TABLE reports ADD COLUMN reviewed_urgency TEXT")

    connection.commit()
    connection.close()


def save_report(report):
    connection = sqlite3.connect("data/reports.db")

    connection.execute("""
    INSERT INTO reports( 
        description, location, category, urgency,suggested_urgency, status
    ) VALUES (?, ?, ?, ?, ?, ?)
    """, (  
            report.description,
            report.location,
            report.category,
            report.urgency,
            report.suggested_urgency,
            report.status
            ))
   

    connection.commit()
    connection.close()


def get_reports():
        connection= sqlite3.connect("data/reports.db")

        reports=connection.execute("""
        SELECT * FROM reports
        """).fetchall()
        connection.close()
        return reports

def get_report_by_id(report_id):
    connection=sqlite3.connect("data/reports.db")

    report=connection.execute("""
    SELECT * FROM reports WHERE report_id =?
    """,(report_id,)).fetchone()

    connection.close()
    return report

def review_report(report_id,reviewed_urgency):
    connection=sqlite3.connect("data/reports.db")

    connection.execute("""
    UPDATE reports
    SET reviewed_urgency=?,status=?
    WHERE report_id = ?
    """,(reviewed_urgency,"Reviewed",report_id))

    connection.commit()
    connection.close()

def update_report_status(report_id,new_status):
    connection=sqlite3.connect("data/reports.db")
   
    if new_status not in ["Approved", "Declined"]:
         connection.close()
         return False

    result = connection.execute("""
    UPDATE reports
    SET status = ?
    WHERE report_id = ?
    """, (new_status, report_id))

    connection.commit()
    success = result.rowcount == 1
    connection.close()
    return success

def create_handoff(report_id):
    connection=sqlite3.connect("data/reports.db")

    report = connection.execute("""
    SELECT status FROM reports
    WHERE report_id = ?
    """, (report_id,)).fetchone()

    if report is None or report[0] != "Approved":
        connection.close()
        return False

    connection.execute("""
    INSERT INTO handoffs (report_id, handoff_status)
   VALUES (?,?) 
   """,(report_id,"Simulated"))
    
    connection.commit()
    connection.close()
    return True

