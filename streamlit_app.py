"""
GFR 2017 Procurement & Tendering RAG Chatbot (Streamlit Cloud Ready)

Embeddings : OpenAI text-embedding-3-small
LLM        : DeepSeek deepseek-chat
Vector DB  : FAISS (in-memory over the hardcoded 3-page GFR policy manual)
"""

import os
from typing import Iterator

os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import streamlit as st
from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_deepseek import ChatDeepSeek
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from gfr_document import GFR_DOCUMENT_TITLE, GFR_PAGES, get_gfr_documents

load_dotenv(override=False)

EMBEDDING_MODEL = "text-embedding-3-small"
LLM_MODEL = "deepseek-chat"

SUGGESTIONS: dict[str, str] = {
    ":blue[:material/gavel:] Open Tender vs Limited Tender thresholds": (
        "When is Advertised/Open Tender (ATE) mandatory compared to Limited Tender Enquiry (LTE), "
        "and what are their minimum bid submission timelines?"
    ),
    ":green[:material/verified_user:] EMD exemptions & Performance Security": (
        "Who is exempt from Bid Security (EMD), and what are the amount, timeline, and validity "
        "rules for Performance Security?"
    ),
    ":orange[:material/policy:] Integrity Pact & Debarment rules": (
        "What is the threshold for an Integrity Pact, and what are the debarment durations and due "
        "process requirements under GFR Rule 151?"
    ),
    ":violet[:material/schedule:] Late bids, L1 negotiation & LD cap": (
        "Can late bids or post-tender negotiations with L1 be accepted, and what is the Liquidated "
        "Damages rate and cap?"
    ),
}

RAG_SYSTEM_PROMPT = """You are a strict, accurate Government Procurement & Tendering assistant specializing in India's General Financial Rules (GFR 2017).

Answer the user's question ONLY using the provided GFR POLICY EXCERPTS below.
Rules you must follow:
1. Ground every claim, number, percentage, threshold, and rule number strictly in the provided excerpts.
2. Cite the page number (e.g., [Page 1], [Page 2], [Page 3]) and GFR Rule number where mentioned in the excerpts.
3. Do NOT use outside knowledge or extrapolate beyond the text.
4. If the answer is not present in the provided excerpts, reply clearly:
   "I cannot find that in the GFR Tendering Policy document provided."

GFR POLICY EXCERPTS:
{context}"""


def get_secret(key_name: str) -> str:
    """Read a secret from Streamlit secrets first, then fall back to environment variables."""
    value = ""
    try:
        if key_name in st.secrets:
            value = str(st.secrets[key_name])
    except Exception:
        value = ""
    if not value:
        value = os.getenv(key_name, "")
    return value.strip().strip('"').strip("'")


@st.cache_resource(show_spinner="Indexing 3-page GFR policy into FAISS...")
def build_vector_store(openai_api_key: str) -> tuple[FAISS, int]:
    """Chunk the 3-page GFR document and build a cached FAISS index."""
    documents = get_gfr_documents()
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=750,
        chunk_overlap=120,
        separators=["\n\n", "\n", ". ", " ", ""],
    )
    chunks = splitter.split_documents(documents)
    embeddings = OpenAIEmbeddings(
        model=EMBEDDING_MODEL,
        api_key=openai_api_key,
    )
    vector_store = FAISS.from_documents(chunks, embeddings)
    return vector_store, len(chunks)


@st.cache_resource
def get_llm(deepseek_api_key: str) -> ChatDeepSeek:
    """Create a cached DeepSeek chat model client."""
    return ChatDeepSeek(
        model=LLM_MODEL,
        api_key=deepseek_api_key,
        temperature=0.0,
        max_tokens=900,
    )


def format_context(docs: list[Document]) -> str:
    """Format retrieved chunks with page citations for the prompt."""
    formatted = []
    for idx, doc in enumerate(docs, start=1):
        page = doc.metadata.get("page", "?")
        formatted.append(f"[Excerpt {idx} | Page {page}]\n{doc.page_content}")
    return "\n\n---\n\n".join(formatted)


def stream_rag_answer(
    llm: ChatDeepSeek,
    question: str,
    retrieved_docs: list[Document],
) -> Iterator[str]:
    """Stream tokens from deepseek-chat grounded strictly in retrieved_docs."""
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", RAG_SYSTEM_PROMPT),
            ("human", "{question}"),
        ]
    )
    chain = prompt | llm
    context_text = format_context(retrieved_docs)
    for chunk in chain.stream({"context": context_text, "question": question}):
        if chunk.content:
            yield str(chunk.content)


def render_retrieved_sources(sources: list[dict[str, str | int]]) -> None:
    """Render retrieved FAISS chunks in an expander so the user can verify grounding."""
    if not sources:
        return
    with st.expander(
        f":material/fact_check: Retrieved GFR context ({len(sources)} chunks)",
        expanded=False,
    ):
        for i, src in enumerate(sources, start=1):
            st.caption(f"Chunk {i} — Page {src['page']}")
            st.markdown(f"```text\n{src['content']}\n```")


def render_document_viewer() -> None:
    """Render the full 3-page GFR policy document for grounding verification."""
    st.subheader(GFR_DOCUMENT_TITLE)
    st.caption(
        "Inspect the complete 3-page hardcoded policy document below to verify that every chatbot answer is grounded."
    )

    col_filter, col_search = st.columns([2, 2], vertical_alignment="bottom")
    with col_filter:
        page_choice = st.segmented_control(
            "Select page",
            options=["All Pages", "Page 1", "Page 2", "Page 3"],
            default="All Pages",
            key="doc_page_filter",
        )
    with col_search:
        search_term = st.text_input(
            "Filter lines by keyword",
            placeholder="e.g. Rule 170, EMD, 25,00,000, debarment...",
            key="doc_search_term",
        ).strip()

    pages_to_show = GFR_PAGES
    if page_choice and page_choice != "All Pages":
        page_num = int(page_choice.split()[-1])
        pages_to_show = [p for p in GFR_PAGES if p["page"] == page_num]

    for page in pages_to_show:
        text = str(page["content"])
        if search_term:
            matching_lines = [
                line for line in text.splitlines() if search_term.lower() in line.lower()
            ]
            if not matching_lines:
                st.info(f"No lines matching `{search_term}` on Page {page['page']}.")
                continue
            display_text = "\n".join(matching_lines)
        else:
            display_text = text

        with st.container(border=True):
            st.markdown(f"#### :material/description: {page['title']}")
            st.text(display_text)


def main() -> None:
    st.set_page_config(
        page_title="GFR Tendering RAG Assistant",
        page_icon=":material/gavel:",
        layout="wide",
    )

    if "messages" not in st.session_state:
        st.session_state.messages = []

    openai_key = get_secret("OPENAI_API_KEY")
    deepseek_key = get_secret("DEEPSEEK_API_KEY")

    with st.sidebar:
        st.header(":material/account_balance: GFR Tendering RAG")
        st.caption("Domain: Public Procurement · Sub-domain: Tendering (GFR 2017)")

        with st.container(border=True):
            st.markdown("**Stack configuration**")
            st.markdown(f"- **Embeddings:** `{EMBEDDING_MODEL}`")
            st.markdown(f"- **LLM:** `{LLM_MODEL}`")
            st.markdown("- **Vector DB:** `FAISS` (3-page policy)")

        top_k = st.slider(
            "Retrieved chunks (k)",
            min_value=2,
            max_value=6,
            value=4,
            help="Number of FAISS chunks injected into DeepSeek's context.",
            key="top_k_slider",
        )

        if st.button(
            "Clear chat history",
            icon=":material/delete_sweep:",
            width="stretch",
            key="clear_chat_btn",
        ):
            st.session_state.messages = []
            st.rerun()

        with st.expander(":material/cloud_upload: API keys & Cloud setup", expanded=False):
            st.caption(
                "Keys are read from `st.secrets` (Streamlit Cloud) or `.env` (local). "
                "You can also temporarily override them below for this session."
            )
            override_openai = st.text_input(
                "OPENAI_API_KEY (optional override)",
                type="password",
                key="override_openai_key",
            ).strip()
            override_deepseek = st.text_input(
                "DEEPSEEK_API_KEY (optional override)",
                type="password",
                key="override_deepseek_key",
            ).strip()
            if override_openai:
                openai_key = override_openai
            if override_deepseek:
                deepseek_key = override_deepseek

    st.title(":material/gavel: GFR Tendering Policy RAG Chatbot")
    st.caption(
        "Ask questions about India's General Financial Rules (GFR 2017) procurement & tendering policy. "
        "Answers are strictly grounded in the 3-page indexed document."
    )

    missing_keys = []
    if not openai_key:
        missing_keys.append("OPENAI_API_KEY")
    if not deepseek_key or deepseek_key == "your_deepseek_api_key_here":
        missing_keys.append("DEEPSEEK_API_KEY")

    tab_chat, tab_doc = st.tabs(
        [":material/chat: Chat Assistant", ":material/menu_book: View GFR Document (3 Pages)"]
    )

    with tab_doc:
        render_document_viewer()

    with tab_chat:
        if missing_keys:
            st.error(
                f"Missing required API key(s): {', '.join(missing_keys)}. "
                "Add them to `.env` locally, `.streamlit/secrets.toml`, or Streamlit Cloud App Secrets.",
                title="API keys required",
            )
            st.stop()

        try:
            vector_store, chunk_count = build_vector_store(openai_key)
        except Exception as exc:
            st.error(
                "Could not build the FAISS index with OpenAI `text-embedding-3-small`. "
                "Please verify that `OPENAI_API_KEY` in Streamlit Cloud **Settings → Secrets** "
                f"(or the sidebar override) is valid and active.\n\nDetails: `{type(exc).__name__}`",
                title="OpenAI authentication / embedding error",
            )
            st.stop()
        llm = get_llm(deepseek_key)
        st.caption(f":material/database: FAISS index ready — 3 pages indexed into {chunk_count} chunks.")

        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])
                if msg["role"] == "assistant" and msg.get("sources"):
                    render_retrieved_sources(msg["sources"])

        prompt = st.chat_input(
            "Ask a question about GFR tendering rules...",
            submit_mode="disable",
            key="gfr_chat_input",
        )

        if not st.session_state.messages:
            suggestions_slot = st.empty()
            selected = suggestions_slot.pills(
                "Suggested GFR questions:",
                list(SUGGESTIONS.keys()),
                label_visibility="collapsed",
                key="gfr_suggestions",
            )
            if selected:
                prompt = SUGGESTIONS[selected]
            if prompt:
                suggestions_slot.empty()

        if prompt:
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            with st.chat_message("assistant"):
                retriever = vector_store.as_retriever(search_kwargs={"k": top_k})
                retrieved_docs = retriever.invoke(prompt)
                sources = [
                    {
                        "page": doc.metadata.get("page", "?"),
                        "content": doc.page_content,
                    }
                    for doc in retrieved_docs
                ]
                placeholder = st.empty()
                chunks_acc: list[str] = []
                for token in stream_rag_answer(llm, prompt, retrieved_docs):
                    chunks_acc.append(token)
                    placeholder.markdown("".join(chunks_acc) + "▌")
                response = "".join(chunks_acc)
                placeholder.markdown(response)
                render_retrieved_sources(sources)

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": response,
                    "sources": sources,
                }
            )


if __name__ == "__main__":
    main()
