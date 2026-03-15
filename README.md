# TF-IDF Search Engine (Python)

A simple search engine implemented in Python using **TF-IDF**, **cosine similarity**, and an **inverted index**.

The project demonstrates basic concepts used in information retrieval systems such as document ranking and text processing.

## Features

- Text preprocessing and tokenization
- Stop-word filtering
- TF-IDF weighting
- Cosine similarity for document ranking
- Inverted index for faster document retrieval

## How it works

1. Documents are tokenized and converted into word frequency dictionaries.
2. An inverted index maps terms to documents.
3. TF-IDF values are computed for all terms.
4. A query is converted into a TF-IDF vector.
5. Cosine similarity is used to rank documents by relevance.

## Example
Enter search term: machine learning

Output:
Relevance: 0.62 - Machine learning algorithms can learn patterns from data
Relevance: 0.51 - Deep learning is a subset of machine learning that uses neural networks

## Running the project

Clone the repository:
git clone https://github.com/barteklewek18-stack/tfidf-search-engine.git

Run the program:
python search_engine.py

Then enter a query in the terminal.

## Concepts used

- Information Retrieval
- TF-IDF
- Cosine Similarity
- Inverted Index
- Vector Space Model
