'''Cora Germany
August 15, 2026
3.3 Group Project - Cassandra Integration
Purpose: Incorporate assigned features that demonstrate my understading of
Cassandra, Python programming, and the data presented in GitHub Archive.'''




import json

# ---------------------------------------------------------
# Load the files.json dataset
# ---------------------------------------------------------
with open("files.json", "r", encoding="utf-8") as file:
    data = json.load(file)

# ---------------------------------------------------------
# Feature 1: Count the number of files per repository
# ---------------------------------------------------------

def count_files_per_repo(data):

    repo_counts = {}

    for item in data:

        repo_name = item.get("repo_name", "")

        # Make sure repo_name contains a /
        if "/" in repo_name:

            # Split owner/repository into two pieces
            username, repository = repo_name.split("/", 1)

            # Add 1 to the repository count
            if repository in repo_counts:
                repo_counts[repository] += 1
            else:
                repo_counts[repository] = 1

    print("\nNUMBER OF FILES PER REPOSITORY")
    print("--------------------------------")

    for repository, count in repo_counts.items():
        print(repository + ": " + str(count))

    return repo_counts


# ---------------------------------------------------------
# Feature 2: Count unique usernames
# ---------------------------------------------------------

def count_unique_users(data):

    usernames = set()

    for item in data:

        repo_name = item.get("repo_name", "")

        if "/" in repo_name:

            # Username is the text before the /
            username, repository = repo_name.split("/", 1)

            # A set only stores unique values
            usernames.add(username)

    print("\nUNIQUE USERNAMES")
    print("--------------------------------")

    for username in usernames:
        print(username)

    print("\nTotal unique usernames: " + str(len(usernames)))

    return len(usernames)


# ---------------------------------------------------------
# Run both features
# ---------------------------------------------------------

count_files_per_repo(data)
count_unique_users(data)
