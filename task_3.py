from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from huggingface_hub import login


login()


def load_documents(path: str):
    loader = DirectoryLoader(
        path,
        glob="*.pdf",
        loader_cls=PyPDFLoader,
        silent_errors=True
    )
    return loader.load()


def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    return splitter.split_documents(documents)


def build_vector_store(chunks):
    embeddings = HuggingFaceEmbeddings(
        model_name="intfloat/e5-small-v2"
    )
    return FAISS.from_documents(chunks, embedding=embeddings)


data_path = r"G:\Assignment_\data"

documents = load_documents(data_path)
chunks = split_documents(documents)


vector_store = build_vector_store(chunks)

retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 2}
)

query = "What is Material Contracts Corpus"
docs = retriever.invoke(query)

print(docs[0].page_content)
