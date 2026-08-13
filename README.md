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
