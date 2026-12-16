import streamlit as st
from planner import load_tracks, best_set, CAMELOT

st.title("DJ Set Planner")

tracks = load_tracks()
st.write(f"{len(tracks)} tracks in your library")

if st.button("Build set"):
    best = best_set(tracks)
    st.subheader(f"{len(best)}-track set")
    st.table([
        {"BPM": t["bpm"], "Key": CAMELOT[t["key"]], "Track": t["title"]}
        for t in best
    ])
