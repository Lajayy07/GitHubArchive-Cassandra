# GitHub Archive Cassandra CRUD Application

## Project Overview

This project is a Python application that uses Apache Cassandra, an open-source NoSQL column-family database, to store, retrieve, and manage GitHub Archive data.

The application reads JSON-formatted data from `Files.json` and stores the information in a Cassandra database. The application allows users to perform basic CRUD operations and search and analyze GitHub repository file data.

The `Files.json` dataset contains 25,000 GitHub file records.

## GitHub Repository

GitHub Username: `Lajayy07`

## Dataset

The application uses the `Files.json` GitHub Archive dataset.

Each record contains the following fields:

- `repo_name` - The name of the GitHub repository.
- `ref` - The Git reference or branch associated with the file.
- `path` - The location and filename of the file within the repository.
- `mode` - The file mode information.
- `id` - The unique identifier for the file record.

Example record:

```json
{
    "repo_name": "enzbang/diouzhtu",
    "ref": "refs/heads/master",
    "path": "gwiad_wiki_service/scripts/do-install.sh",
    "mode": "33261",
    "id": "49365044eed28769152726537f00a93a68988b07"
}

--------------


README for FEATURE Section

Overview

This portion of the group project uses Python to analyze the files.json dataset from the GitHubArchive-Folder. Only the repo_name field from this dataset is used for these features.
The repo_name field is formatted as:

username/repository
For example:
octocat/Hello-World
In this example:
•	octocat is the username.
•	Hello-World is the repository name.
The Python program separates these two values by splitting the repo_name field at the /.

Feature 1: Count the Number of Files per Repository

This feature counts how many file records are associated with each repository in the files.json dataset.
The repository name is identified as the text after the / in the repo_name field.
Example:
repo_name = "octocat/Hello-World"
repository = "Hello-World"
A Python dictionary is used to keep track of each repository and increase its count whenever the repository appears again in the dataset.
Example output:
NUMBER OF FILES PER REPOSITORY
--------------------------------
Hello-World: 5
PythonProject: 3
DatabaseApp: 7
This feature demonstrates the use of:
•	Reading JSON data with Python
•	String manipulation using split()
•	Python dictionaries
•	Loops and conditional statements
•	Counting records from the GitHub Archive dataset


Feature 2: Count Unique Usernames

This feature determines the total number of unique usernames found in the files.json dataset.
The username is identified as the text before the / in the repo_name field.
Example:
repo_name = "octocat/Hello-World"
username = "octocat"
A Python set is used to store usernames because a set automatically prevents duplicate values from being stored.
For example, if the dataset contains:
alice/project1
alice/project2
bob/project3
mary/project4
bob/project5
the unique usernames are:
alice
bob
mary
The result would be:
Total unique usernames: 3
This feature demonstrates the use of:
•	Reading GitHub Archive data with Python
•	Extracting values from strings
•	Python sets
•	Removing duplicate values
•	Counting unique records


Dataset Used
Both features use only:
files.json
from the provided:
GitHubArchive-Folder
No additional GitHub Archive datasets are used for these features.


Python Concepts Used
The features use basic Python programming concepts, including:
•	json library
•	Functions
•	for loops
•	if statements
•	Dictionaries
•	Sets
•	String split() method
•	len() function
These features provide simple analysis of the GitHub Archive data while demonstrating how Python can organize, count, and summarize information that can be stored and processed as part of the Cassandra group project.

