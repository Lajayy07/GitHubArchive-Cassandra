"""

Name: Alex Wiley
Assignment: Week 3 - 3.3 Cassandra Integration

Purpose: Developed two features for this week's deliverables to perform analytical aggregate functions
on the data present in the Files.json file from the GitHubArchive provided for the project.

"""
import matplotlib.pyplot as plt

def top_ten_users(conn):

    query = 'USE repodata;'

    conn.execute(query)

    query = 'SELECT repoowner, path FROM files;'

    output = conn.execute(query)

    file_counts = {}

    for row in output:
        if row.repoowner not in file_counts:
            file_counts[row.repoowner] = set()

        file_counts[row.repoowner].add(row.path)

    owner_counts = {}

    for owner, files in file_counts.items():
        owner_counts[owner] = len(files)

    top_ten = sorted(
        owner_counts.items(),
        key=lambda x: x[1],
        reverse=True
    )[:10]

    print("Top 10 Repo Owners: ")
    for owner, count in top_ten:
        print(owner, count)

    return top_ten

def top_ten_user_visual(top_ten):

    owners = []
    file_totals = []

    for owner, count in top_ten:
        owners.append(owner)
        file_totals.append(count)

    plt.bar(owners, file_totals)

    plt.title("Top 10 Repository Owners by Unique Files")
    plt.xlabel("Repository Owner")
    plt.ylabel("Number of Unique Files")

    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    plt.show()