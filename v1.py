import streamlit as st
from pinecone import Pinecone 


#Access  
api_key = st.secrets["pinecone_api_key"]
index_url = st.secrets["index_host_url"]
pc = Pinecone(api_key = api_key)
index = pc.Index(host = index_url)

#Streamlit Front End
st.set_page_config(page_title="Semantic Search & Bill Titles")
st.title("Semantic Search: Bill Titles")
st.write(
    "Semantic search uses Machine Learning and Natural Language Processing to search based on the meaning and intent behind a phrase. Semantic search could improve relevance of recommendations to users.")

st.write("Data was collected on Gov Info's API and was last refreshed on May 7th, 2026. The data used for embedding includes the Bill or Resolution Title, Date Issued and One of the Sponsor's Name. You may see duplicate records in your output.")

st.write("")
query = st.text_input("Enter a question or phrase!", placeholder="e.g., data centers & land use")
if st.button("Search"):
    if not query:
        st.warning("Please enter a query or a phrase first.")
    else:
        with st.spinner("Querying Pinecone..."):
            results = index.search(
                namespace="congress_test_2",
                inputs={"text": query},
                top_k=5,
                fields=["chunk_text", "Sponsor Name"]
            )
            
        st.divider()
        st.subheader("Top 5 Matches")

        for hit in results.result.hits:
            data = hit.fields
            bill_text = data.get('chunk_text', 'No text available')
            sponsor = data.get('Sponsor Name', 'Unknown Sponsor')
            score = round(hit.score, 3)

            # 4. Display in Streamlit
            st.markdown(f"### {bill_text}")
            st.write(f"**Sponsor:** {sponsor}")
#            st.caption(f"Match Score: {score}")
            st.write("---") # Add a separator between bills