from langchain.text_splitter import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

# Load PDF
loader = PyPDFLoader(r"C:\Users\admin\Desktop\Langchian_Prompts\langchain-document-loaders\dl-curriculum.pdf")
docs = loader.load()

# Split text
splitter = CharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=0,
    separator="\n"   # use newline instead of empty string
)

result = splitter.split_documents(docs)

# Debug: how many chunks?
print(f"Total chunks: {len(result)}")

# Safely print first or second chunk if exists
if len(result) > 1:
    print(result[1].page_content)
else:
    print(result[0].page_content)
