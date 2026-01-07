import streamlit as st
import utils
import pandas as pd

st.set_page_config(page_title="Readability Analyzer", page_icon="📖")

st.title("📖 Readability Score Analyzer")
st.write("Upload a document (PDF, DOCX, or TXT) to calculate its Flesch-Kincaid readability scores.")

uploaded_files = st.file_uploader("Choose files", type=["txt", "pdf", "docx"], accept_multiple_files=True)

if uploaded_files:
    if st.button("Process Files"):
        results = []
        
        with st.spinner(f"Processing {len(uploaded_files)} files..."):
            # Progress bar
            progress_bar = st.progress(0)
            
            for i, uploaded_file in enumerate(uploaded_files):
                text = utils.extract_text(uploaded_file)
                
                if text and "Error" not in text and len(text.strip()) > 0:
                    scores = utils.analyze_readability(text)
                    if scores:
                        # Add filename to scores
                        scores["Filename"] = uploaded_file.name
                        results.append(scores)
                
                # Update progress
                progress_bar.progress((i + 1) / len(uploaded_files))
                
        if results:
            st.success(f"Successfully processed {len(results)} files!")
            
            # DataFrame creation
            df = pd.DataFrame(results)
            
            # Reorder columns to put Filename first
            cols = ["Filename"] + [c for c in df.columns if c != "Filename"]
            df = df[cols]
            
            st.subheader("📊 Detailed Results")
            st.dataframe(df, use_container_width=True)
            
            # CSV Export
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="Download Results as CSV",
                data=csv,
                file_name="readability_scores.csv",
                mime="text/csv",
            )
            
            # Summary Metrics (Average)
            st.divider()
            st.subheader("📈 Batch Summary")
            col1, col2 = st.columns(2)
            with col1:
                avg_ease = df["Flesch Reading Ease"].mean()
                st.metric("Average Reading Ease", f"{avg_ease:.1f}")
            with col2:
                avg_grade = df["Flesch-Kincaid Grade"].mean()
                st.metric("Average Grade Level", f"{avg_grade:.1f}")
    
        elif uploaded_files:
            st.warning("No valid text could be extracted from the uploaded files.")
