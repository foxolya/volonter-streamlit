# pages/helpplace.py - Сторінка для вибору місця волонтерства

import streamlit as st
import db
import sqlite3


def helpplace():
    db.init_db_add_helpplace()

    # 1. Ініціалізація стану
    if "show_form" not in st.session_state:
        st.session_state.show_form = False

    # 2. Кнопка відкриття форми
    if st.button("Додати місце волонтерства"):
        st.session_state.show_form = True

    # 3. Якщо форма відкрита — показуємо її
    if st.session_state.show_form:
        category = st.selectbox(
            "Оберіть категорію волонтерства",
            db.volunteer_categories
        )

        details = st.text_area(
            "Опишіть, що саме необхідно зробити у цій категорії волонтерства"
        )

        time = st.number_input(
            "Вкажіть приблизну кількість годин, які ви готові виділити",
            min_value=1,
            max_value=100,
            step=1
        )

        if st.button("Зберегти місце волонтерства"):
            if not category or not details:
                st.error("Поля обов'язкові для заповнення")
                return

            conn = sqlite3.connect(db.DB_FILE)
            c = conn.cursor()
            c.execute("""
                INSERT INTO helpplace (category, details, time)
                VALUES (?, ?, ?)
            """, (category, details, time))
            conn.commit()
            conn.close()

            st.success("Місце волонтерства успішно додано!")

            # 4. Закриваємо форму після збереження
            st.session_state.show_form = False


def print_helpplace():
    st.subheader("Перегляньте де є потреба волонтерити",text_alignment="center")
    st.markdown("""
    <div style="display: grid; grid-template-columns: 1fr 2fr;">
        <div><b>Категорія, час</b></div>
        <div><b>Опис діяльності</b></div>
    </div>
    <hr style="margin-top: 5px;">
    """, unsafe_allow_html=True)


    place = db.get_helpplaces()

    if not place:
        st.info("Поки що немає жодного запису.")
        return

    for row in place:
        # 4 значень: id, category, details, time
        id, category, details, time = row

        col1, col2 = st.columns([1, 2])  # права колонка ширша

        with col1:
            st.markdown(f"**{category}** ")
            st.write(f"Час: {time} год.")

        with col2:
            st.write(f" {details}")

        st.markdown("---")