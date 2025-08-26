import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Genomic Variant Explorer 🧬", page_icon="🧬", layout="wide")
st.title("Genomic Variant Explorer 🧬")
st.markdown("Upload a **VCF file** → parse SNPs & indels, annotate with dbSNP/ClinVar IDs, and explore interactively 🌸")

uploaded_file = st.file_uploader("Upload VCF file", type=["vcf"])

if uploaded_file:
    rows = []
    for line in uploaded_file:
        line = line.decode("utf-8").strip()
        if line.startswith("#"):
            continue
        parts = line.split("\t")
        chrom, pos, var_id, ref, alt, qual, filt, info = parts[:8]
        clinvar = "CLN=" + info.split("CLN=")[1].split(";")[0] if "CLN=" in info else "-"
        dbsnp = "rs" + info.split("rs")[1].split(";")[0] if "rs" in info else "-"
        rows.append([chrom, pos, ref, alt, dbsnp, clinvar])
    
    df = pd.DataFrame(rows, columns=["Chromosome", "Position", "Ref", "Alt", "dbSNP", "ClinVar"])
    st.subheader("📊 Parsed Variants")
    st.dataframe(df, use_container_width=True)

    st.download_button("⬇️ Download Table (CSV)", df.to_csv(index=False), "variants.csv", "text/csv")

    st.subheader("🔎 Quick Summary")
    st.write(f"Total Variants: **{len(df)}**")
    st.write("Unique Chromosomes:", df["Chromosome"].nunique())
else:
    st.info("Upload a `.vcf` file to get started 🌼")
