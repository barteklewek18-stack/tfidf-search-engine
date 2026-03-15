import re
import math


def idf(documents, term,):
    if not isinstance(term, str):
        raise TypeError("Term must be a string.")
    N = len(documents)
    df = 0
    
    for doc in documents:
        doc_con=concordance(doc)
        if term.lower() in doc_con:
            df += 1
    if df == 0:
        return 0
    else:
       return math.log(N / df)

def tf_idf(doc, documents, idf_values):
    if not isinstance(doc, str):
        raise TypeError("Document must be a string.")
    if not isinstance(documents, list):
        raise TypeError("Documents must be a list of strings.")
    tf_idf_dict = {}
    doc_con=concordance(doc)
    for term, tf in doc_con.items():
        #idf_value = idf(documents, term)
        tf_idf_dict[term] = (tf/ max(doc_con.values()) )* idf_values[term]
    return tf_idf_dict

def concordance(document):
    if type(document) is not str:
        raise TypeError("Input must be a string.")
    temp=re.findall(r"\b[a-zA-Z0-9']+\b", document.lower())
    stop_words = {'the', 'is', 'at', 'which', 'on', 'and', 'a', 'an', 'in', 'to', 'of', 'for', 'with', 'that', 'by', 'this', 'it', 'as', 'are', 'from',"i", "oraz", "ma", "jest", "to", "w", "na", "że", "ale", "do", "tak", "jak", "czy", "co", "jego", "jej"}
    con={}
    for word in temp:
        if word in stop_words:
            continue
        if word in con:
            con[word] += 1
        else:
            con[word] = 1
    return con

def magnitude(concordance):
    if type(concordance) is not dict:
        raise TypeError("Input must be a dictionary.")
    mag = 0
    for word, count in concordance.items():
        mag += count ** 2
    return math.sqrt(mag)

def relation(concordance1, concordance2):
    if type(concordance1) is not dict or type(concordance2) is not dict:
        raise TypeError("Both inputs must be dictionaries.")
    rel = 0
    for word,count in concordance1.items():
        if word in concordance2:
            rel+= count * concordance2[word]
    c1_mag = magnitude(concordance1)
    c2_mag = magnitude(concordance2)
    if c1_mag == 0 or c2_mag == 0:
        return 0
    else:
        return rel / (c1_mag * c2_mag)
    
def idf_cache(documents):
    inverted_index = {}
    idf_cache_dict = {}
    N = len(documents)
    df_dict = {}
    for i, doc in enumerate(documents):
        doc_con=concordance(doc)
        for term in doc_con.keys():
            if term not in inverted_index:
                inverted_index[term] = set()
            inverted_index[term].add(i)
            if term not in df_dict:
                df_dict[term] = 1
            else:
                df_dict[term] += 1
    
    for term, df in df_dict.items():
        idf_cache_dict[term] = math.log((N+1)/(df+1))+1
    return idf_cache_dict,inverted_index
                

    

documents = [
    "Python is a popular programming language for data science and machine learning",
    "Machine learning algorithms can learn patterns from data",
    "Deep learning is a subset of machine learning that uses neural networks",
    "Python is widely used in web development and backend systems",
    "C++ is a powerful language used in game engines and high performance systems",
    "Operating systems manage hardware resources and provide system calls",
    "The Linux kernel is written mostly in C",
    "Computer science includes algorithms data structures and complexity theory",
    "Sorting algorithms like quicksort and mergesort are fundamental",
    "Databases store data and support efficient query processing",
    "SQL is commonly used to query relational databases",
    "Search engines use inverted indexes and ranking algorithms",
    "Information retrieval systems rank documents based on relevance",
    "TF IDF and cosine similarity are classic techniques in search engines",
    "Neural networks are used in deep learning models"
]

idf_values,inverted_index=idf_cache(documents)
index = [tf_idf(doc, documents, idf_values) for doc in documents]
search_term = input("Enter search term: ")
search_con=tf_idf(search_term, documents, idf_values)

if not any(term in idf_values for term in search_con):
    print("No relevant documents found.")
    exit()

union=set()
for term in search_con.keys():
    if term in inverted_index:
        union.update(inverted_index[term])
        



matches = []
for i, con in enumerate(index):
    if i in union:
        rel = relation(search_con,con)
        if rel>0.2:
            matches.append((rel, documents[i]))

matches.sort(reverse=True)
for rel, doc in matches:
    print(f' Relevance: {rel:.4f} , Document: {doc}')