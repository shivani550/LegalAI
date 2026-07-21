import streamlit as st

from pdf_reader import extract_text
from llm import generate_response


# -----------------------------------
# Page Configuration
# -----------------------------------

st.set_page_config(
    page_title="AI Document Q&A",
    page_icon="📄",
    layout="centered"
)


# -----------------------------------
# Application Title
# -----------------------------------

st.title("📄 AI Document Q&A")

st.write(
    "Upload a PDF and ask questions about its content."
)


# -----------------------------------
# PDF Upload
# -----------------------------------

uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)


# -----------------------------------
# Process PDF
# -----------------------------------

if uploaded_file is not None:

    st.success(
        f"Uploaded: {uploaded_file.name}"
    )

    # Save uploaded PDF temporarily

    pdf_path = "uploads/" + uploaded_file.name

    with open(pdf_path, "wb") as file:

        file.write(
            uploaded_file.getbuffer()
        )

    # Extract text

    document = extract_text(
        pdf_path
    )

    st.success(
        "PDF processed successfully!"
    )


    # -----------------------------------
    # Ask Question
    # -----------------------------------

    question = st.text_input(
        "Ask a question about the document"
    )


    # -----------------------------------
    # Generate Answer
    # -----------------------------------

    if st.button("Get Answer"):

        if question:

            with st.spinner(
                "Generating answer..."
            ):

                answer = generate_response(
                    document,
                    question
                )


            # -----------------------------------
            # Display Answer
            # -----------------------------------

            st.subheader("🤖 Answer")

            st.write(answer)

        else:

            st.warning(
                "Please enter a question."
            )