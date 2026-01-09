# all_vol.py - Сторінка для перегляду всіх записів волонтерської діяльності

import streamlit as st
from db import get_volunteers
from PIL import Image
import io


def print_vol():
    # Заголовок сторінки
    st.subheader("Волонтерська діяльність",text_alignment="center")

    st.caption("Усі додані записи про волонтерську активність")

    volunteers = get_volunteers()

    if not volunteers:
        st.info("Поки що немає жодного запису.")
        return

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
