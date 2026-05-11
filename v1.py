import streamlit as st
from pinecone import Pinecone 


#Access  
api_key = st.secrets["pinecone_api_key"]
index_url = st.secrets["index_host_url"]
pc = Pinecone(api_key = api_key)
index = pc.Index(host = index_url)

#Streamlit Front End
st.set_page_config(page_title="Semantic Search & Bill Titles")
st.title("Use Semantic Search to Search through 119th Congressional Bills")
query = st.text_input("Enter your question:", placeholder="e.g., Which bills address data centers & land use?")
if st.button("Search"):
    if not query:
        st.warning("Please enter a query first.")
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
            st.caption(f"Match Score: {score}")
            st.write("---") # Add a separator between bills