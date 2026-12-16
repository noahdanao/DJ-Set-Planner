import streamlit as st
from planner import load_tracks, best_set, build_set, CAMELOT

st.title("DJ Set Planner")

tracks = load_tracks()
st.write(f"{len(tracks)} tracks in your library")

titles = [t["title"] for t in tracks]
choice = st.selectbox("Opening track", ["Auto (longest set)"] + titles)

if st.button("Build set"):
    if choice == "Auto (longest set)":
        playlist = best_set(tracks)
    else:
        for track in tracks:
            if track["title"] == choice:
                start = track
                break
        playlist = build_set(tracks, start)

    st.subheader(f"{len(playlist)}-track set")
    st.table([
        {"BPM": round(t["bpm"]), "Key": CAMELOT[t["key"]], "Track": t["title"]}
        for t in playlist
    ])

    st.subheader("Tempo across the set")
    st.line_chart([t["bpm"] for t in playlist])