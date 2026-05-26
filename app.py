import streamlit as st
import matplotlib.pyplot as pit
import pandas as pd
import numpy as np
import openpyxl

st.set_page_config(
    page_title="Mi primera app",
    layout="centered"
)

df = pd.DataFrame({
    'Columna 1': np.random.random(10),
    'Columna 2': np.random.random(10),
    'Columna 3': np.random.random(10)
})

tab1, tab2, tab3, tab4 = st.tabs(["Texto y markdam", "Visualizacion de datos", "Elementos interactivos", "Mensajes de estado"])

#####################################
with tab1:
    col1, col2 = st.columns(2)
    with col1:
        st.title("This is the title")
        st.header("This is the header")
        st.subheader("this is th a subheader")
        st.markdown("This is a markdown, **bold**,*cursive*, ***NegritaItalica***")
    with col2:
        st.caption("This is a caption")
        st.code("Import streamlit as st \n st.set_page_config(page_title= 'Mi primera app'),"
        "page_icon= ':material/thumb_up:' \n, layout = 'centered') st.title('Este es el titulo')")
        "Hola Mundo"
        st.text("Esto es texto comun y corriente")

#####################################
with tab2:
    st.subheader("Carga de archivos")
    file = st.file_uploader(label="Carga el archivo", type=["csv", "xls", "xlsx"], help="Formatos soportados: csv, xls, xlsx")
    if file is not None:

        try:
            file_name = file.name
            extencion = file_name.split(".")[-1]
            if extencion == "xlsx":
                df = pd.read_excel(file, engine="openpyxl")
                st.success("Archivo cargado correctamente")
            elif extencion =="csv":
                df. pd.read_csv(file)
                st.success("Archivo cargado correctamente")
                pd.read

        except Exception as e:
            st.error(f"Hubo un error al cargar el archivo: {str(e)}")
        st.dataframe(df)

    st.subheader ("Uso multimedia")
    st.image("imagen.png")
    st.audio("audio.mp3")
    st.video("video.mp4")

    grafico = st.checkbox("¿Quieres ver un grafico?", value=False)

    if grafico:
        fig, ax = pit.subplots()
        ax.plot(df['Columna 1'], df['Columna 2'])
        st.pyplot(fig)
    
#####################################
with tab3:
    st.header('Elementos interactivos')
    col1, col2 = st.columns(2)
    with col1:
        st.subheader('Entrada de texto')
        nombre = st.text_input("Escribe un nombre: ")
        st.write(f"Hola {nombre}")

        st.subheader("Estradas numericas")
        edad = st.number_input("Ingresa un numero", min_value=1, max_value=100, value=18)
        st.write(f"Tienes: {edad}")

        st.subheader("Slider")
        experiencia = st.slider("Años de experiencia: ", 0, 30, 0, 1)
        st.write(f"Tienes {experiencia} años de experiencia")
        st.subheader("Seleccion de opciones multiples")
        opciones = st.selectbox("Selecciona una opcion" ,["1", "2", "3", "4"], help = "Elije una opcion", placeholder = "Selecciona una opcion")

        st.subheader("Seleccion multiple")
        multi_opt = st.multiselect("Lenguejes de programacion", ["java", "Python" , "C", "C++", "JavaScript"], max_selections = 4,default=None, placeholder="Seleccione 4 opciones")
        st.write(f"Los lenguejes son {multi_opt}")

    with col2:
        st.subheader("Checkbox y radio button")
        idioma = st.radio("Selecciona tu idioma nativo: ", ["Ingles", "Español", "Frances", "Aleman", "Italiano"])
        st.write(f"Haz seleccionado el idioma {idioma}")

        st.subheader("Data & time input")
        date = st.date_input("Fecha de entrega")
        time = st.time_input("Hora de entrega")

        st.header("Botones:")
        st.button("No hace nada")
        if (st.button("Ejecutar analisis")):
            st.write("Ejecutando analisis...")

        estado = st.button("Cambiar estado", type='primary')
        if estado:
            st.write("Boton oprimido")
        else:
            st.write("Boton desOprimido")
        st.link_button("ir a youtube", "https://www.youtube.com")
        st.download_button("Descargar", "nada-jpg")
        #st.form_sumit_button("registrar")

#####################################
with tab4:
    st.subheader ("Mensaje de estado")
    if st.button("Mensaje de exito"):
        st.success("Proceso exitoso")
    if st.button("Mensaje de abvertencia"):
        st.warning("Advertencia")
    if st.button("Mensaje de error"):
        st.error("Error en el proceso")
    if st.button("Mensaje informatico"):
        st.info("Mas informacion")

if __name__ == "__main__":
    pass
