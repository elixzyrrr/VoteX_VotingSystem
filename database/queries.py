from database.db_connector import connect_to_db

def insert_student(student_data):
    try:
        conn = connect_to_db()
        if conn is None:
            return False

        cursor = conn.cursor()

        # Check duplicate email
        cursor.execute("SELECT * FROM student WHERE StudentEmail = %s", (student_data[4],))
        if cursor.fetchone():
            print("Student with this email already exists.")
            return False

        query = """INSERT INTO student (studentID, FullName, Program, YearLevel, StudentEmail, Password)
                   VALUES (%s, %s, %s, %s, %s, %s)"""
        cursor.execute(query, student_data)
        conn.commit()
        return True

    except Exception as e:
        print(f"Error inserting student: {e}")
        return False

    finally:
        if conn:
            cursor.close()
            conn.close()


    # GET INFO | FETCHING INFO BY A DATA
def get_student_by_id(student_id):
    try:
        conn = connect_to_db()
        if conn is None:
            print("DEBUG: No database connection")
            return None

        cursor = conn.cursor()
        cursor.execute(
            "SELECT studentID, FullName, Program, YearLevel, StudentEmail, Password FROM student WHERE studentID=%s",
            (student_id,)
        )
        result = cursor.fetchone()
        if result:
            student = (str(result[0]), result[1], result[2], result[3], result[4], result[5])
            print("DEBUG: Student found by ID:", student)
            return student
        else:
            print(f"DEBUG: Student not found for ID={student_id}")
            return None
    except Exception as e:
        print("DEBUG: get_student_by_id error:", e)
        return None


def get_student_by_email(email):
    try:
        conn = connect_to_db()
        if conn is None:
            print("DEBUG: No database connection")
            return None

        cursor = conn.cursor()
        cursor.execute(
            "SELECT studentID, FullName, Program, YearLevel, StudentEmail, Password FROM student WHERE StudentEmail=%s",
            (email,)
        )
        result = cursor.fetchone()
        if result:
            student = (str(result[0]), result[1], result[2], result[3], result[4], result[5])
            print("DEBUG: Student found by Email:", student)
            return student
        else:
            print(f"DEBUG: Student not found for Email={email}")
            return None
    except Exception as e:
        print("DEBUG: get_student_by_email error:", e)
        return None

def get_admin_by_email(email):
    try:
        conn = connect_to_db()
        if conn is None:
            print("DEBUG: No database connection")
            return None

        cursor = conn.cursor()
        cursor.execute(
            "SELECT adminID, FullName, Email, Password FROM admin WHERE Email=%s",
            (email,)
        )
        result = cursor.fetchone()
        if result:
            admin = (str(result[0]), result[1], result[2], result[3])
            print("DEBUG: Admin found by Email:", admin)
            return admin
        else:
            print(f"DEBUG: Admin not found for Email={email}")
            return None
    except Exception as e:
        print("DEBUG: get_admin_by_email error:", e)
        return None
    finally:
        if conn:
            cursor.close()
            conn.close()

def get_staff_by_email(email):
    try:
        conn = connect_to_db()
        if conn is None:
            print("DEBUG: No database connection")
            return None

        cursor = conn.cursor()
        cursor.execute(
            "SELECT staffID, FullName, Email, Password FROM staff WHERE Email=%s",
            (email,)
        )
        result = cursor.fetchone()
        if result:
            staff = (str(result[0]), result[1], result[2], result[3])
            print("DEBUG: Staff found by Email:", staff)
            return staff
        else:
            print(f"DEBUG: Staff not found for Email={email}")
            return None
    except Exception as e:
        print("DEBUG: get_staff_by_email error:", e)
        return None
    finally:
        if conn:
            cursor.close()
            conn.close()

def insert_login_record(studentID, loginType, loginValue):
    try:
        conn = connect_to_db()
        if conn is None:
            print("Database connection failed in insert_login_record.")
            return False

        cursor = conn.cursor()
        query = """
            INSERT INTO login_record (studentID, loginType, loginValue)
            VALUES (%s, %s, %s)
        """
        cursor.execute(query, (studentID, loginType, loginValue))
        conn.commit()
        return True

    except Exception as e:
        print("Error inserting login record:", e)
        return False

    finally:
        if conn:
            cursor.close()
            conn.close()

def get_login_records():
    try:
        conn = connect_to_db()
        if conn is None:
            return []
        cursor = conn.cursor()
        query = """
            SELECT l.loginID, s.FullName, l.loginValue, l.loginType, l.timestamp
            FROM login_record l
            LEFT JOIN student s ON l.studentID = s.studentID
            ORDER BY l.timestamp DESC;
        """
        cursor.execute(query)
        return cursor.fetchall()
    except Exception as e:
        print("Error fetching login records:", e)
        return []
    finally:
        if conn:
            cursor.close()
            conn.close()

def delete_login_record_by_id(login_id):
    try:
        conn = connect_to_db()
        if conn is None:
            return False
        cursor = conn.cursor()
        cursor.execute("DELETE FROM login_record WHERE loginID = %s", (login_id,))
        conn.commit()
        return True
    except Exception as e:
        print("Error deleting login record by id:", e)
        return False
    finally:
        if conn:
            cursor.close()
            conn.close()

# UPDATE INFO

def update_student_password(student_id, new_password):
    try:
        conn = connect_to_db()
        if conn is None:
            return False

        cursor = conn.cursor()
        query = """UPDATE student SET Password = %s WHERE studentID = %s"""
        cursor.execute(query, (new_password, student_id))
        conn.commit()
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        print(f"Error updating password: {e}")
        return False


def delete_student(student_id):
    try:
        conn = connect_to_db()
        if conn is None:
            return False

        cursor = conn.cursor()
        query = "DELETE FROM student WHERE studentID = %s"
        cursor.execute(query, (student_id,))
        conn.commit()
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        print(f"Error deleting student: {e}")
        return False


# CANDIDATE MANAGEMENT

def get_all_candidates():
    try:
        conn = connect_to_db()
        cursor = conn.cursor()

        query = """
        SELECT c.candidateID,
               s.FullName,
               p.positionName,
               pl.partylistName,
               c.Description,
               c.Platforms,
               s.Program,       
               s.YearLevel,
               c.photo_path
        FROM candidate c
        JOIN student s ON c.studentID = s.studentID
        JOIN position p ON c.positionID = p.positionID
        JOIN partylist pl ON c.partylistID = pl.partylistID
        """
        cursor.execute(query)
        results = cursor.fetchall()
        return results

    except Exception as e:
        print("Error loading candidates:", e)
        return []

    finally:
        if conn:
            cursor.close()
            conn.close()

def get_position_id_by_name(position_name):
    try:
        conn = connect_to_db()
        cursor = conn.cursor()
        query = "SELECT positionID FROM position WHERE positionName = %s"
        cursor.execute(query, (position_name,))
        result = cursor.fetchone()
        return result[0] if result else None
    except Exception as e:
        print("Error getting position ID:", e)
        return None
    finally:
        if conn:
            cursor.close()
            conn.close()

def get_partylist_id_by_name(partylist_name):
    try:
        conn = connect_to_db()
        cursor = conn.cursor()
        query = "SELECT partylistID FROM partylist WHERE partylistName = %s"
        cursor.execute(query, (partylist_name,))
        result = cursor.fetchone()
        return result[0] if result else None
    except Exception as e:
        print("Error getting partylist ID:", e)
        return None
    finally:
        if conn:
            cursor.close()
            conn.close()

# ADD CANDIDATES

def add_candidate(student_id, positionID, partylistID, description, platforms="", photo_path=None):
    conn = None
    cursor = None
    try:
        print("Connecting to database...")
        conn = connect_to_db()
        if conn is None:
            print("Database connection failed.")
            return False
        print("Connected to database.")

        cursor = conn.cursor()

        student_id = str(student_id).strip()
        if not student_id:
            print("Student ID is empty.")
            return False

        print(f"Checking if student exists: {student_id}")
        cursor.execute("SELECT * FROM student WHERE studentID = %s", (student_id,))
        if cursor.fetchone() is None:
            print("No such student ID found.")
            return False

        print("Checking if student is already a candidate...")
        cursor.execute("SELECT * FROM candidate WHERE studentID = %s", (student_id,))
        if cursor.fetchone():
            print("Student is already a candidate.")
            return False

        print("Inserting candidate into database...")
        query = """
            INSERT INTO candidate (studentID, positionID, partylistID, Description, Platforms, photo_path)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        cursor.execute(query, (student_id, positionID, partylistID, description, platforms, photo_path))
        conn.commit()
        print("Candidate added successfully.")
        return True

    except Exception as e:
        import traceback
        print("Error adding candidate:", e)
        traceback.print_exc()
        return False

    finally:
        if cursor:
            try:
                cursor.close()
            except:
                pass
        if conn:
            try:
                conn.close()
            except:
                pass
        print("Database connection closed.")

# Update candidate
def update_candidate(candidate_id, positionID, partylistID, description):
    try:
        conn = connect_to_db()
        cursor = conn.cursor()
        query = """UPDATE candidate
                   SET positionID = %s, partylistID = %s, Description = %s
                   WHERE candidateID = %s"""
        cursor.execute(query, (positionID, partylistID, description, candidate_id))
        conn.commit()
        return True
    except Exception as e:
        print("Error updating candidate:", e)
        return False
    finally:
        if conn:
            cursor.close()
            conn.close()

# Delete candidate
def delete_candidate(candidateID):
    try:
        db = get_connection()
        cursor = db.cursor()
        sql = "DELETE FROM candidates WHERE candidateID = %s"
        cursor.execute(sql, (candidateID,))
        db.commit()
        return True
    except Exception as e:
        print("Error deleting candidate:", e)
        return False
    finally:
        cursor.close()
        db.close()


# VOTE TRANSACTIONS
def get_position_id_by_name(position_name):
    """
    Get the positionID from the 'position' table based on positionName.
    """
    try:
        conn = connect_to_db()
        cursor = conn.cursor()
        query = "SELECT positionID FROM position WHERE positionName = %s"
        cursor.execute(query, (position_name,))
        result = cursor.fetchone()
        return result[0] if result else None
    except Exception as e:
        print("Error getting position ID:", e)
        return None
    finally:
        if conn:
            cursor.close()
            conn.close()

def has_student_voted(studentID, positionName):
    """Check if the student has already voted for this position"""
    try:
        conn = connect_to_db()
        if conn is None:
            return False

        cursor = conn.cursor()
        query = """
        SELECT b.botoID
        FROM boto b
        JOIN candidate c ON b.candidateID = c.candidateID
        JOIN position p ON c.positionID = p.positionID
        WHERE b.studentID = %s AND p.positionName = %s
        """
        cursor.execute(query, (studentID, positionName))
        result = cursor.fetchone()
        return bool(result)

    except Exception as e:
        print("Error checking vote:", e)
        return False
    finally:
        if conn:
            cursor.close()
            conn.close()


def insert_boto(studentID, candidateID):
    """Insert a vote record into boto table"""
    try:
        conn = connect_to_db()
        if conn is None:
            return None

        cursor = conn.cursor()
        query = "INSERT INTO boto (studentID, candidateID) VALUES (%s, %s)"
        cursor.execute(query, (studentID, candidateID))
        conn.commit()
        return cursor.lastrowid  # return the new botoID

    except Exception as e:
        print("Error inserting boto:", e)
        return None
    finally:
        if conn:
            cursor.close()
            conn.close()

def insert_votetransaction(studentID, botoID):
    """Log the vote transaction"""
    try:
        conn = connect_to_db()
        if conn is None:
            return False

        cursor = conn.cursor()
        query = """
        INSERT INTO votetransaction (voteStatus, studentID, botoID)
        VALUES ('Submitted', %s, %s)
        """
        cursor.execute(query, (studentID, botoID))
        conn.commit()
        return True

    except Exception as e:
        print("Error inserting votetransaction:", e)
        return False
    finally:
        if conn:
            cursor.close()
            conn.close()


# GET DATA FOR GRAPHS

def get_votes_per_hour():
    """Fetch total votes per hour from today's date"""
    try:
        conn = connect_to_db()
        if conn is None:
            print("Database connection failed in get_votes_per_hour.")
            return []

        cursor = conn.cursor()
        query = """
            SELECT HOUR(timestamp) AS hour, COUNT(*) AS vote_count
            FROM boto
            WHERE DATE(timestamp) = CURDATE()
            GROUP BY HOUR(timestamp)
            ORDER BY hour;
        """
        cursor.execute(query)
        results = cursor.fetchall()

        data = []
        for hour, count in results:
            formatted_hour = f"{hour:02d}:00"
            data.append((formatted_hour, count))

        return data

    except Exception as e:
        print("Error fetching votes per hour:", e)
        return []

    finally:
        if conn:
            cursor.close()
            conn.close()

def get_candidate_count():
    try:
        conn = connect_to_db()
        if conn is None:
            print("Database connection failed in get_candidate_count.")
            return 0

        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM candidate")
        result = cursor.fetchone()
        return result[0] if result else 0

    except Exception as e:
        print("Error fetching candidate count:", e)
        return 0

    finally:
        if conn:
            cursor.close()
            conn.close()

def get_student_participation():
    """Returns the percentage of students who have voted out of total students"""
    try:
        conn = connect_to_db()
        if conn is None:
            print("Database connection failed in get_student_participation.")
            return 0

        cursor = conn.cursor()

        # Count distinct students who voted (in boto)
        cursor.execute("SELECT COUNT(DISTINCT studentID) FROM boto WHERE studentID IS NOT NULL")
        voted_students = cursor.fetchone()[0] or 0

        # Count total students
        cursor.execute("SELECT COUNT(*) FROM student")
        total_students = cursor.fetchone()[0] or 1  # prevent division by zero

        participation = (voted_students / total_students) * 100
        return round(participation, 2)

    except Exception as e:
        print("Error calculating student participation:", e)
        return 0

    finally:
        if conn:
            cursor.close()
            conn.close()

def get_total_votes():
    try:
        conn = connect_to_db()
        if conn is None:
            print("Database connection failed in get_total_votes.")
            return 0

        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM boto")
        result = cursor.fetchone()
        return result[0] if result else 0

    except Exception as e:
        print("Error fetching total votes:", e)
        return 0

    finally:
        if conn:
            cursor.close()
            conn.close()

def get_student_voted_positions_count(student_id):
    try:
        conn = connect_to_db()
        cursor = conn.cursor()
        query = """
        SELECT COUNT(DISTINCT p.positionID)
        FROM boto b
        JOIN candidate c ON b.candidateID = c.candidateID
        JOIN position p ON c.positionID = p.positionID
        WHERE b.studentID = %s
        """
        cursor.execute(query, (student_id,))
        result = cursor.fetchone()
        return result[0] if result else 0
    finally:
        if conn:
            cursor.close()
            conn.close()

def get_position_count():
    try:
        conn = connect_to_db()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM position")
        result = cursor.fetchone()
        return result[0] if result else 0
    finally:
        if conn:
            cursor.close()
            conn.close()

    # fetchea the total vote count of each candidate
def get_vote_overview():
    try:
        conn = connect_to_db()
        cursor = conn.cursor()

        query = """
            SELECT 
                c.candidateID,
                s.FullName AS candidate_name,
                p.positionName,
                COUNT(b.botoID) AS vote_count
            FROM candidate c
            JOIN student s ON c.studentID = s.studentID
            JOIN position p ON c.positionID = p.positionID
            LEFT JOIN boto b ON c.candidateID = b.candidateID
            GROUP BY c.candidateID
            ORDER BY vote_count DESC;
        """
        cursor.execute(query)
        results = cursor.fetchall()
        cursor.close()
        conn.close()
        return results

    except Exception as e:
        print("Error fetching vote overview:", e)
        return []

    # this is for the pie chart, fetching the active and inactive students
def get_student_activity_stats():
    try:
        conn = connect_to_db()
        if conn is None:
            print("Database connection failed in get_student_activity_stats.")
            return (0, 0)

        cursor = conn.cursor()
        query = """
            SELECT 
                SUM(CASE WHEN COALESCE(login_counts.cnt, 0) >= 2 THEN 1 ELSE 0 END) AS active_students,
                SUM(CASE WHEN COALESCE(login_counts.cnt, 0) = 0 THEN 1 ELSE 0 END) AS inactive_students
            FROM student s
            LEFT JOIN (
                SELECT studentID, COUNT(*) AS cnt
                FROM login_record
                GROUP BY studentID
            ) AS login_counts
            ON s.studentID = login_counts.studentID;
        """
        cursor.execute(query)
        result = cursor.fetchone()
        return result if result else (0, 0)

    except Exception as e:
        print("Error fetching student activity stats:", e)
        return (0, 0)
    finally:
        if conn:
            cursor.close()
            conn.close()


    # CONTACT SUPPORT DATA
def insert_support_request(issue_type, message, student_id=""):
    try:
        conn = connect_to_db()
        cursor = conn.cursor()

        sql = """
            INSERT INTO support_requests (issue_type, message, student_id)
            VALUES (%s, %s, %s)
        """
        cursor.execute(sql, (issue_type, message, student_id))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Error inserting support request: {e}")
        return False


    def get_support_request_counts():
        try:
            conn = connect_to_db()
            if conn is None:
                return {"Technical Issue": 0, "Ballot Questions": 0, "Login Reports": 0}

            cursor = conn.cursor()
            cursor.execute("""
                SELECT issue_type, COUNT(*) 
                FROM support_requests 
                GROUP BY issue_type
            """)
            rows = cursor.fetchall()

            # default values
            counts = {
                "Technical Issue": 0,
                "Ballot Questions": 0,
                "Login Reports": 0
            }

            for issue_type, count in rows:
                if issue_type in counts:
                    counts[issue_type] = count

            return counts

        except Exception as e:
            print("Error fetching support request counts:", e)
            return {"Technical Issue": 0, "Ballot Questions": 0, "Login Reports": 0}
        finally:
            if conn:
                cursor.close()
                conn.close()

def get_total_tech_issues():
    """Return total number of Technical Issue requests."""
    try:
        conn = connect_to_db()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT COUNT(*) 
            FROM support_requests 
            WHERE issue_type = 'Technical Issue'
        """)
        result = cursor.fetchone()
        return result[0] if result else 0
    except Exception as e:
        print("Error fetching technical issue count:", e)
        return 0
    finally:
        if conn:
            cursor.close()
            conn.close()


def get_total_faqs():
    """Return total number of Ballot Question (FAQ) requests."""
    try:
        conn = connect_to_db()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT COUNT(*) 
            FROM support_requests 
            WHERE issue_type = 'Ballot Questions'
        """)
        result = cursor.fetchone()
        return result[0] if result else 0
    except Exception as e:
        print("Error fetching FAQ count:", e)
        return 0
    finally:
        if conn:
            cursor.close()
            conn.close()


def get_total_login_reports():
    """Return total number of Login Report requests."""
    try:
        conn = connect_to_db()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT COUNT(*) 
            FROM support_requests 
            WHERE issue_type = 'Login Reports'
        """)
        result = cursor.fetchone()
        return result[0] if result else 0
    except Exception as e:
        print("Error fetching login report count:", e)
        return 0
    finally:
        if conn:
            cursor.close()
            conn.close()

def get_all_support_requests():
    try:
        conn = connect_to_db()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT requestID, issue_type, message, student_id, created_at FROM support_requests")
        result = cursor.fetchall()
        return result
    except Exception as e:
        print("Error fetching support requests:", e)
        return []
    finally:
        if conn:
            cursor.close()
            conn.close()