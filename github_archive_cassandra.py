import json
import os
from collections import Counter

from cassandra.cluster import Cluster
from cassandra.query import SimpleStatement


# ============================================================
# GitHub Archive Cassandra CRUD Application
# ============================================================
# This application reads GitHub Archive data from Files.json
# and stores the information in an Apache Cassandra database.
#
# Dataset fields:
#   repo_name
#   ref
#   path
#   mode
#   id
#
# CRUD operations:
#   Create - Add a new file record
#   Read   - Retrieve a file record
#   Update - Modify a file record
#   Delete - Remove a file record
#
# Additional features:
#   1. Repository statistics
#   2. File extension statistics
#   3. Git reference/branch statistics
# ============================================================


# -----------------------------
# Configuration
# -----------------------------

CASSANDRA_HOST = "127.0.0.1"
CASSANDRA_PORT = 9042

KEYSPACE = "github_archive"
TABLE = "files_by_repo"

DATA_FILE = "Files.json"


# -----------------------------
# Cassandra Connection
# -----------------------------

def connect_to_cassandra():
    """Connect to Cassandra and create the keyspace/table if needed."""

    print("\nConnecting to Cassandra...")

    try:
        cluster = Cluster([CASSANDRA_HOST], port=CASSANDRA_PORT)
        session = cluster.connect()

        # Create the keyspace.
        session.execute(f"""
            CREATE KEYSPACE IF NOT EXISTS {KEYSPACE}
            WITH replication = {{
                'class': 'SimpleStrategy',
                'replication_factor': 1
            }}
        """)

        session.set_keyspace(KEYSPACE)

        # Create the main table.
        session.execute(f"""
            CREATE TABLE IF NOT EXISTS {TABLE} (
                repo_name TEXT,
                file_id TEXT,
                ref TEXT,
                path TEXT,
                mode TEXT,
                PRIMARY KEY (repo_name, file_id)
            )
        """)

        print("Connected successfully.")
        print(f"Keyspace: {KEYSPACE}")
        print(f"Table: {TABLE}")

        return cluster, session

    except Exception as error:
        print("\nERROR: Could not connect to Cassandra.")
        print(error)
        return None, None


# -----------------------------
# Load JSON Data
# -----------------------------

def load_json_data(session):
    """Load records from Files.json into Cassandra."""

    if not os.path.exists(DATA_FILE):
        print(f"\nERROR: {DATA_FILE} was not found.")
        print("Make sure Files.json is in the same directory as this program.")
        return

    print("\nLoading GitHub Archive data...")
    print(f"Reading: {DATA_FILE}")

    insert_query = session.prepare(f"""
        INSERT INTO {TABLE}
        (repo_name, file_id, ref, path, mode)
        VALUES (?, ?, ?, ?, ?)
    """)

    count = 0

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:

            # Files.json is newline-delimited JSON.
            for line in file:
                line = line.strip()

                if not line:
                    continue

                try:
                    record = json.loads(line)

                    repo_name = record.get("repo_name")
                    ref = record.get("ref")
                    path = record.get("path")
                    mode = record.get("mode")
                    file_id = record.get("id")

                    # Skip incomplete records.
                    if not all([
                        repo_name,
                        ref,
                        path,
                        mode,
                        file_id
                    ]):
                        continue

                    session.execute(
                        insert_query,
                        (
                            repo_name,
                            file_id,
                            ref,
                            path,
                            str(mode)
                        )
                    )

                    count += 1

                except json.JSONDecodeError:
                    print("Warning: Skipping invalid JSON record.")

        print(f"\nSuccessfully loaded {count:,} records into Cassandra.")

    except Exception as error:
        print("\nERROR while loading data:")
        print(error)


# -----------------------------
# READ
# -----------------------------

def read_record(session):
    """Read a single file record."""

    repo_name = input("\nEnter repository name: ").strip()
    file_id = input("Enter file ID: ").strip()

    query = f"""
        SELECT repo_name, file_id, ref, path, mode
        FROM {TABLE}
        WHERE repo_name = %s
        AND file_id = %s
    """

    try:
        row = session.execute(
            query,
            (repo_name, file_id)
        ).one()

        if row:
            print("\nRecord Found")
            print("-" * 60)
            print(f"Repository : {row.repo_name}")
            print(f"File ID    : {row.file_id}")
            print(f"Reference  : {row.ref}")
            print(f"Path       : {row.path}")
            print(f"Mode       : {row.mode}")
        else:
            print("\nNo record was found.")

    except Exception as error:
        print("\nERROR reading record:")
        print(error)


# -----------------------------
# SEARCH BY REPOSITORY
# -----------------------------

def search_repository(session):
    """Display all files associated with a repository."""

    repo_name = input("\nEnter repository name: ").strip()

    query = f"""
        SELECT repo_name, file_id, ref, path, mode
        FROM {TABLE}
        WHERE repo_name = %s
    """

    try:
        rows = session.execute(query, (repo_name,))

        count = 0

        print("\nRepository Files")
        print("=" * 80)

        for row in rows:
            count += 1

            print(f"\nFile #{count}")
            print(f"ID   : {row.file_id}")
            print(f"Ref  : {row.ref}")
            print(f"Path : {row.path}")
            print(f"Mode : {row.mode}")

        if count == 0:
            print("No files found for this repository.")
        else:
            print(f"\nTotal files found: {count}")

    except Exception as error:
        print("\nERROR searching repository:")
        print(error)


# -----------------------------
# CREATE
# -----------------------------

def create_record(session):
    """Create a new file record."""

    print("\nCREATE NEW FILE RECORD")
    print("-" * 40)

    repo_name = input("Repository name: ").strip()
    file_id = input("File ID: ").strip()
    ref = input("Reference: ").strip()
    path = input("File path: ").strip()
    mode = input("File mode: ").strip()

    if not all([
        repo_name,
        file_id,
        ref,
        path,
        mode
    ]):
        print("\nERROR: All fields are required.")
        return

    query = f"""
        INSERT INTO {TABLE}
        (repo_name, file_id, ref, path, mode)
        VALUES (%s, %s, %s, %s, %s)
    """

    try:
        session.execute(
            query,
            (
                repo_name,
                file_id,
                ref,
                path,
                mode
            )
        )

        print("\nRecord created successfully.")

    except Exception as error:
        print("\nERROR creating record:")
        print(error)


# -----------------------------
# UPDATE
# -----------------------------

def update_record(session):
    """Update an existing file record."""

    print("\nUPDATE FILE RECORD")
    print("-" * 40)

    repo_name = input("Repository name: ").strip()
    file_id = input("File ID: ").strip()

    # First retrieve the existing record.
    select_query = f"""
        SELECT repo_name, file_id, ref, path, mode
        FROM {TABLE}
        WHERE repo_name = %s
        AND file_id = %s
    """

    try:
        row = session.execute(
            select_query,
            (repo_name, file_id)
        ).one()

        if not row:
            print("\nRecord not found.")
            return

        print("\nPress Enter to keep the current value.")

        new_ref = input(f"Reference [{row.ref}]: ").strip()
        new_path = input(f"Path [{row.path}]: ").strip()
        new_mode = input(f"Mode [{row.mode}]: ").strip()

        if not new_ref:
            new_ref = row.ref

        if not new_path:
            new_path = row.path

        if not new_mode:
            new_mode = row.mode

        update_query = f"""
            UPDATE {TABLE}
            SET ref = %s,
                path = %s,
                mode = %s
            WHERE repo_name = %s
            AND file_id = %s
        """

        session.execute(
            update_query,
            (
                new_ref,
                new_path,
                new_mode,
                repo_name,
                file_id
            )
        )

        print("\nRecord updated successfully.")

    except Exception as error:
        print("\nERROR updating record:")
        print(error)


# -----------------------------
# DELETE
# -----------------------------

def delete_record(session):
    """Delete an existing file record."""

    print("\nDELETE FILE RECORD")
    print("-" * 40)

    repo_name = input("Repository name: ").strip()
    file_id = input("File ID: ").strip()

    confirm = input(
        "Are you sure you want to delete this record? (y/n): "
    ).strip().lower()

    if confirm != "y":
        print("\nDelete cancelled.")
        return

    query = f"""
        DELETE FROM {TABLE}
        WHERE repo_name = %s
        AND file_id = %s
    """

    try:
        session.execute(
            query,
            (repo_name, file_id)
        )

        print("\nRecord deleted successfully.")

    except Exception as error:
        print("\nERROR deleting record:")
        print(error)


# -----------------------------
# Get All Records
# -----------------------------

def get_all_records(session):
    """Retrieve all records for analytics."""

    query = f"""
        SELECT repo_name, file_id, ref, path, mode
        FROM {TABLE}
    """

    try:
        return list(session.execute(query))

    except Exception as error:
        print("\nERROR retrieving records:")
        print(error)
        return []


# -----------------------------
# FEATURE 1
# Repository Statistics
# -----------------------------

def repository_statistics(session):
    """Display repositories with the largest number of files."""

    print("\nREPOSITORY STATISTICS")
    print("=" * 60)

    rows = get_all_records(session)

    if not rows:
        print("No records available.")
        return

    repository_counts = Counter()

    for row in rows:
        repository_counts[row.repo_name] += 1

    print("\nTop repositories by number of files:\n")

    for repo_name, count in repository_counts.most_common(10):
        print(f"{count:6} files  |  {repo_name}")

    print(
        f"\nTotal repositories analyzed: "
        f"{len(repository_counts):,}"
    )


# -----------------------------
# FEATURE 2
# File Extension Statistics
# -----------------------------

def file_extension_statistics(session):
    """Analyze file types using file paths."""

    print("\nFILE EXTENSION STATISTICS")
    print("=" * 60)

    rows = get_all_records(session)

    if not rows:
        print("No records available.")
        return

    extension_counts = Counter()

    for row in rows:

        path = row.path.lower()

        if "." in path:
            extension = "." + path.rsplit(".", 1)[1]
        else:
            extension = "[no extension]"

        extension_counts[extension] += 1

    print("\nMost common file types:\n")

    for extension, count in extension_counts.most_common(15):
        print(f"{count:6} files  |  {extension}")

    print(
        f"\nDifferent file types found: "
        f"{len(extension_counts):,}"
    )


# -----------------------------
# FEATURE 3
# Git Reference Statistics
# -----------------------------

def reference_statistics(session):
    """Analyze Git references/branches."""

    print("\nGIT REFERENCE STATISTICS")
    print("=" * 60)

    rows = get_all_records(session)

    if not rows:
        print("No records available.")
        return

    reference_counts = Counter()

    for row in rows:
        reference_counts[row.ref] += 1

    print("\nMost common Git references:\n")

    for reference, count in reference_counts.most_common(15):
        print(f"{count:6} files  |  {reference}")

    print(
        f"\nDifferent references found: "
        f"{len(reference_counts):,}"
    )


# -----------------------------
# ANALYTICS MENU
# -----------------------------

def analytics_menu(session):
    """Display the application's three analytical features."""

    while True:

        print("\n")
        print("=" * 60)
        print("              GITHUB ARCHIVE ANALYTICS")
        print("=" * 60)
        print("1. Repository Statistics")
        print("2. File Extension Statistics")
        print("3. Git Reference Statistics")
        print("4. Return to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            repository_statistics(session)

        elif choice == "2":
            file_extension_statistics(session)

        elif choice == "3":
            reference_statistics(session)

        elif choice == "4":
            break

        else:
            print("\nInvalid choice. Please try again.")


# -----------------------------
# RECORD COUNT
# -----------------------------

def show_record_count(session):
    """Display the total number of records."""

    query = f"""
        SELECT COUNT(*)
        FROM {TABLE}
    """

    try:
        row = session.execute(query).one()

        print(
            f"\nTotal records in Cassandra: "
            f"{row.count:,}"
        )

    except Exception as error:
        print("\nERROR getting record count:")
        print(error)


# -----------------------------
# MAIN MENU
# -----------------------------

def display_menu():
    """Display the main application menu."""

    print("\n")
    print("=" * 65)
    print("       GITHUB ARCHIVE CASSANDRA CRUD APPLICATION")
    print("=" * 65)
    print("1. Load Files.json into Cassandra")
    print("2. Read a File Record")
    print("3. Search Files by Repository")
    print("4. Create a File Record")
    print("5. Update a File Record")
    print("6. Delete a File Record")
    print("7. GitHub Archive Analytics")
    print("8. Show Total Record Count")
    print("9. Exit")
    print("=" * 65)


# -----------------------------
# MAIN PROGRAM
# -----------------------------

def main():

    cluster, session = connect_to_cassandra()

    if session is None:
        print("\nApplication cannot continue without Cassandra.")
        return

    try:

        while True:

            display_menu()

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                load_json_data(session)

            elif choice == "2":
                read_record(session)

            elif choice == "3":
                search_repository(session)

            elif choice == "4":
                create_record(session)

            elif choice == "5":
                update_record(session)

            elif choice == "6":
                delete_record(session)

            elif choice == "7":
                analytics_menu(session)

            elif choice == "8":
                show_record_count(session)

            elif choice == "9":
                print("\nThank you for using the application.")
                break

            else:
                print("\nInvalid choice. Please enter 1-9.")

    except KeyboardInterrupt:
        print("\n\nApplication stopped by user.")

    finally:

        if cluster:
            cluster.shutdown()

        print("Cassandra connection closed.")


if __name__ == "__main__":
    main()

