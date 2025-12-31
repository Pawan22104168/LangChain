from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('dl-curriculum.pdf')

docs = loader.load()

print(len(docs))

print(docs[0].page_content)
print(docs[1].metadata)

# Relevant Docs
# https://www.youtube.com/redirect?event=video_description&redir_token=QUFFLUhqbG5XbzR3NUEyUzFYYXkxeGZla2gzMlc0ZGZSd3xBQ3Jtc0tuNmxhSUpIcndFREgyVjBGQlR3QmxxNzkzbzBJMmNuazNSNHhhVi1rdm1VOHcyU2lMcWNCNnhzSzZ5LTZ5dFE3NXQ5dXpIZzdIMW9mSVZEMFFYeFZMLXRuUGhEazBMeXE2M3M4d3VVaVJ4VXd0ZGpSVQ&q=https%3A%2F%2Fpython.langchain.com%2Fdocs%2Fconcepts%2Fdocument_loaders%2F&v=bL92ALSZ2Cg