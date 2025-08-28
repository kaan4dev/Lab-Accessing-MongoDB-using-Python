# Lab: Accessing MongoDB using Python

This repository demonstrates basic operations for accessing and manipulating MongoDB databases using Python and the `pymongo` library. The examples cover connecting to a MongoDB server, listing databases, inserting documents, and retrieving data.

## Contents

- **mongo_connect.py**: Connects to a MongoDB server and lists available databases.
- **mongo_query.py**: Inserts a document into a collection and prints all documents in the collection.
- **mongo_practice.py**: Inserts multiple documents to illustrate MongoDB concepts and prints them.

## Prerequisites

- Python 3.x
- `pymongo` library (`pip install pymongo`)
- Access to a running MongoDB server

## Usage

1. Ensure your MongoDB server is running and accessible.
2. Update the connection parameters (`user`, `password`, `host`) in the scripts if necessary.
3. Run any of the scripts using Python:

    ```bash
    python mongo_connect.py
    python mongo_query.py
    python mongo_practice.py
    ```

## Script Details

### mongo_connect.py

- Connects to the MongoDB server.
- Lists and prints the names of all databases.
- Closes the connection.

### mongo_query.py

- Connects to the MongoDB server.
- Selects the `training` database and the `python` collection.
- Inserts a sample document.
- Retrieves and prints all documents from the collection.
- Closes the connection.

### mongo_practice.py

- Connects to the MongoDB server.
- Selects the `training` database and the `mongodb_glossary` collection.
- Inserts multiple documents illustrating key MongoDB terms.
- Prints all documents from the collection.
- Closes the connection.
