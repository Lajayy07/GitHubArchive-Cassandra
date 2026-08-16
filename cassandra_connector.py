"""

Name: Alex Wiley
Assignment: Week 3 - 3.3 Cassandra Integration

Purpose: Connect to Cassandra cluster and return connection for other programs within the modular
Python structure to communciate and perform actions.

"""

import json
from cassandra.cluster import Cluster

def cass_connector():
    #Prompt user when script starts
    print("Connecting to Cassandra...")
    #Connect to Cassandra
    cluster = Cluster()
    session = cluster.connect()
    return session

def load_data(conn):
    #Create a keyspace and connect to it
    keyspace = '''
        CREATE KEYSPACE IF NOT EXISTS repodata
        WITH replication =
        {'class': 'SimpleStrategy', 'replication_factor':1};
        '''

    conn.execute(keyspace)
    query = 'USE repodata;'
    conn.execute(query)

    #Create a table within the keyspace
    newTable = '''
        CREATE TABLE IF NOT EXISTS files(
        RepoID text PRIMARY KEY,
        RepoName text, 
        RepoOwner text,
        Ref text,
        Path text,
        Mode int
        );
        '''

    conn.execute(newTable)
    
    #Import data from JSON file
    print("Importing data from file...")
    for line in open ('Files.json', 'r'):
        dataSet = json.loads(line)

        #Prepare INSERT statement to add in new data into Files
        insertRepoFilesPrep = '''
            INSERT INTO files (RepoID, RepoName, RepoOwner, Ref, Path, Mode)
            VALUES (%s, %s, %s, %s, %s, %s);
            '''
        #Execute INSERT statement using the JSON dataset 
        conn.execute(insertRepoFilesPrep, 
        [dataSet["id"],
        dataSet["repo_name"].split("/")[1],
        dataSet["repo_name"].split("/")[0],
        dataSet["ref"], 
        dataSet["path"],
        int(dataSet["mode"])])

    #Notify when data import is complete
    print("Data imported successfully!")