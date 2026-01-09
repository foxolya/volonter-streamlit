# charts.py - Відповідає за відображення графіків та статистики волонтерської діяльності

import streamlit as st
import pandas as pd
import altair as alt
from db import get_volunteers

def plot_hours_by_category():
    """Відображає графік суми годин по категоріях"""
    volunteers = get_volunteers()

    if not volunteers:
        st.info("Поки що немає жодного запису для відображення графіку")
        return

    # Створюємо DataFrame
    df = pd.DataFrame(volunteers, columns=["id", "name", "hours", "category", "description", "photo"])
    
    # Групуємо по категорії та сумуємо години
    df_grouped = df.groupby("category", as_index=False)["hours"].sum()

    # Створюємо стовпчиковий графік Altair
    chart = alt.Chart(df_grouped).mark_bar(color="#4CAF50").encode(
        x=alt.X("category", sort="-y", title="Категорія волонтерської діяльності"),
        y=alt.Y("hours", title="Сума годин"),
        tooltip=["category", "hours"]
    ).properties(
        width=700,
        height=400,
        title="Графік кількості годин по категоріях"
    )

    st.altair_chart(chart)



def show_top_category():
    volunteers = get_volunteers()
    
    if not volunteers:
        st.info("Поки що немає жодного запису для аналізу")
        return

    # Створюємо DataFrame
    df = pd.DataFrame(volunteers, columns=["id", "name", "hours", "category", "description", "photo"])

    # Групуємо по категорії та сумуємо години
    df_grouped = df.groupby("category", as_index=False)["hours"].sum()

    # Знаходимо категорію з максимальною сумою годин
    top_row = df_grouped.loc[df_grouped["hours"].idxmax()]

    st.info(f"Категорія з найбільшою кількістю годин: **{top_row['category']}** — {top_row['hours']} годин")


