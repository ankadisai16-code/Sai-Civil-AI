
import streamlit as st
from google import genai
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)
@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

@st.cache_data
def generate_embeddings(chunks):
    model = load_model()
    return model.encode(chunks)




st.set_page_config(
    page_title="Sai Civil AI",
    page_icon="🏗️",
    layout="wide"
)

st.title("🏗️ Sai Civil AI")

st.subheader("Intelligent Construction Assistant")

st.sidebar.title("Sai Civil AI")

menu = st.sidebar.radio(
    "Select a service",
    [
        "AI Document Assistant",
        "Construction Calculator"
    ]
)

st.sidebar.info(
    "AI-powered tools for civil engineers"
)

if menu == "Construction Calculator":

    st.header("Concrete Material and Cost Calculator")

    length = st.number_input(
        "Length (metres)", min_value=0.0, value=4.0
    )

    width = st.number_input(
        "Width (metres)", min_value=0.0, value=5.0
    )

    thickness = st.number_input(
        "Thickness (metres)", min_value=0.0, value=0.15
    )

    cement_rate = st.number_input(
        "Cement price per bag (INR)",
        min_value=0.0, value=400.0
    )

    sand_rate = st.number_input(
        "Sand price per cubic metre (INR)",
        min_value=0.0, value=1500.0
    )

    aggregate_rate = st.number_input(
        "Aggregate price per cubic metre (INR)",
        min_value=0.0, value=1200.0
    )

    if st.button("Calculate"):

        import math

        volume = length * width * thickness
        dry_volume = volume * 1.54

        cement = (dry_volume / 5.5) * 1440 / 50
        sand = dry_volume * 1.5 / 5.5
        aggregate = dry_volume * 3 / 5.5

        cement_bags = math.ceil(cement)

        total_cost = (
            cement_bags * cement_rate
            + sand * sand_rate
            + aggregate * aggregate_rate
        )

        st.success("Calculation completed!")

        st.metric("Concrete Volume", f"{volume:.2f} m³")
        st.metric("Cement Required", f"{cement_bags} bags")
        st.metric("Sand Required", f"{sand:.2f} m³")
        st.metric("Aggregate Required", f"{aggregate:.2f} m³")
        st.metric("Estimated Material Cost", f"₹{total_cost:,.2f}")

    st.caption(
        "Preliminary estimate using a nominal 1:1.5:3 mix. "
        "Not a structural mix design."
    )

    st.stop()


st.write("Welcome to your AI-powered construction assistant.")

uploaded_file = st.file_uploader(
    "Upload your construction document",
    type=["pdf"]
)

if uploaded_file is not None:
    reader = PdfReader(uploaded_file)

    full_text = ""

    for page in reader.pages:
        full_text += (page.extract_text() or "") + "\n"

    st.success("PDF uploaded successfully!")

    st.write("Total pages:", len(reader.pages))
    st.write("Total words:", len(full_text.split()))

    with st.expander("View extracted text"):
        st.write(full_text)

    chunk_size = 300
    overlap = 100
    chunks = []

    for i in range(0, len(full_text), chunk_size - overlap):
        chunk = full_text[i:i + chunk_size]
        chunks.append(chunk)

    st.write("Total chunks:", len(chunks))

    if not chunks or not full_text.strip():
        st.warning("No readable text found.")
        st.stop()

    with st.spinner("Processing document..."):
        model = load_model()
        embeddings = generate_embeddings(chunks)

    st.success("Document is ready for AI questions!")




if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask a construction-related question")

if question:
    if uploaded_file is None:
        st.warning("Please upload a PDF first.")

    else:
        with st.chat_message("user"):
            st.write(question)

        

        st.session_state.messages.append(
            {"role": "user", "content": question}
        )


        with st.spinner("Sai Civil AI is thinking..."):
            question_embedding = model.encode([question])

            scores = cosine_similarity(
                question_embedding, embeddings
            )[0]

            best_index = scores.argmax()

            context = chunks[best_index]

            prompt = f"""
            You are Sai Civil AI, a construction assistant.
            Answer only the specific question asked.
            Use only the provided context.
            Keep the answer short and direct.
            If the answer is unavailable, say Information not found.

            Context: {context}

            Question: {question}
            """

            
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

                
            

        with st.chat_message("assistant"):
            st.write(response.text)

        

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response.text
            }
        )



