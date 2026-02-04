# all_vol.py - Сторінка для перегляду всіх записів волонтерської діяльності

import streamlit as st
from db import get_volunteers, volunteer_categories
from PIL import Image
import io


def print_vol():
    # Заголовок сторінки
    st.subheader("Волонтерська діяльність",text_alignment="center")

    st.caption("Усі додані записи про волонтерську активність")

    # 1) Стан фільтра (щоб вибір зберігався між перерендером)
    if "vol_category_filter" not in st.session_state:
        st.session_state.vol_category_filter = "Усі категорії"

    # 2) Форма фільтрації
    with st.form("vol_filter_form", clear_on_submit=False):
        selected = st.selectbox(
            "Категорія",
            ["Усі категорії"] + volunteer_categories,
            index=(["Усі категорії"] + volunteer_categories).index(st.session_state.vol_category_filter)
        )
        col_a, col_b = st.columns(2)
        with col_a:
            apply_filter = st.form_submit_button("Фільтрувати")
        with col_b:
            reset_filter = st.form_submit_button("Скинути")

    if apply_filter:
        st.session_state.vol_category_filter = selected

    if reset_filter:
        st.session_state.vol_category_filter = "Усі категорії"

    # 3) Витягуємо дані з урахуванням фільтра
    volunteers = get_volunteers(st.session_state.vol_category_filter)

    if not volunteers:
        st.info("Поки що немає жодного запису.")
        return

    # ... далі твій існуючий цикл for vol in volunteers:


    # volunteers = get_volunteers()

    # if not volunteers:
    #     st.info("Поки що немає жодного запису.")
    #     return

    for vol in volunteers:
        # 6 значень: id, name, hours, category, description, photo
        id, name, hours, category, description, photo_bytes = vol

        # Картка одного запису
        with st.container():
            col1, col2 = st.columns([2, 1])

            with col1:
                # Основна інформація
                st.markdown(f"### {name}")
                st.markdown(f"**Категорія:** {category}")
                st.markdown(f"**Години:** {hours}")

                # Опис (без обрізання)
                st.write(description)

            with col2:
                # Фото волонтерської діяльності
                if photo_bytes:
                    image = Image.open(io.BytesIO(photo_bytes))
                    st.image(image, width=180)

            # Розділювач між записами
            st.markdown("---")
