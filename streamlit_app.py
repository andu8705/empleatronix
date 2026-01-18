import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title('EMPLEATRONIX')
# st.image("img/empleatronix.png")
st.write("Todos los datos sobre los empleados en una aplicación.")

empleados = pd.read_csv("employees.csv")
st.dataframe(empleados, hide_index=True)

st.divider()

col1, col2, col3 = st.columns(3, vertical_alignment="bottom")

with col1:
    color = st.color_picker("Elige un color para las barras:","#3475B9")

with col2:
    nombres = st.toggle("Mostrar nombres", value=True)

with col3:
    sueldos = st.toggle("Mostrar sueldos", value=False)

fig, ax = plt.subplots()

barras = ax.barh(empleados["full name"], empleados["salary"], color=color)

if not nombres:
    ax.set_yticklabels([])
    ax.set_yticks([])

if sueldos:
    for barra in barras:
        ancho = barra.get_width()
        ax.text(ancho + 100, barra.get_y() + barra.get_height()/2, f'{int(ancho)}€', va='center')
        
ax.set_xlim(0, 4500)

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

fig.patch.set_facecolor('white')
ax.set_facecolor('white')

st.pyplot(fig, use_container_width=True)

st.write("© Andrei Munteanu Popa")