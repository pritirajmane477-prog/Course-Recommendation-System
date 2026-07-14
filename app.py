import pandas as pd
import streamlit as st
import pickle
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="Course Recommender", page_icon="🎓")

st.title("🎓 Course Recommender System")
st.write("Discover your next course to learn ✨")

with open("courses.pkl", "rb") as file:
    df = pickle.load(file)

with open("vector.pkl", "rb") as file:
    vector = pickle.load(file)

courses = sorted(df['course_title'].tolist())

name = st.selectbox("📘 Select a course you've completed", courses)

def get_name_by_index(i):
    if i < len(df) and i > 0:
        return df.loc[i, 'course_title']
    return ''

def get_index_from_name(name):
    clean_user_name = name.strip().lower().replace(' ', '').replace('-', '')
    match = df[df['course_title'].str.lower().str.replace(' ', '').str.replace('-', '') == clean_user_name]
    if not match.empty:
        return match.index[0]
    return -1

def difficulty_badge(level):
    level = str(level).lower()
    if 'beginner' in level:
        return "🟢 Beginner"
    elif 'intermediate' in level:
        return "🟡 Intermediate"
    elif 'advanced' in level:
        return "🔴 Advanced"
    else:
        return "⚪ " + str(level)

if st.button("✨ Recommend", use_container_width=True):
    index = get_index_from_name(name)
    if index == -1:
        st.error("❌ Course not found. Please check the spelling and try again.")
    else:
        with st.spinner("🔍 Finding courses for you..."):
            selected_vector = vector[index]
            similarity_scores = cosine_similarity(selected_vector, vector)[0]
            similarity_indexes = list(enumerate(similarity_scores))
            similarity_indexes = sorted(similarity_indexes, key=lambda x: x[1], reverse=True)

        st.subheader(f"💡 Because you completed '{name}':")
        st.caption("Here's what you might enjoy next")

        medals = ["🥇", "🥈", "🥉", "4️⃣", "5️⃣"]

        for rank, i in enumerate(range(1, 6)):
            course_idx = similarity_indexes[i][0]
            title = df.loc[course_idx, 'course_title']
            org = df.loc[course_idx, 'course_organization']
            rating = df.loc[course_idx, 'course_rating']
            difficulty = difficulty_badge(df.loc[course_idx, 'course_difficulty'])
            enrolled = df.loc[course_idx, 'course_students_enrolled']

            with st.container(border=True):
                st.markdown(f"**{medals[rank]} {title}**")
                st.write(f"🏫 {org}")
                st.write(f"⭐ {rating}  •  👥 {enrolled:,} enrolled  •  {difficulty}")