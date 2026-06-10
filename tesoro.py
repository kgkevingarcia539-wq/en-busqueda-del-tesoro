import streamlit as st
import pandas as pd

st.set_page_config(page_title="Rastreador Villavicencio", layout="wide")
st.title("🛰️ ¡Rastreador en Villavicencio: Caliente o Frío!")

# =====================================================================
# SOLUCIÓN DEFINITIVA AL ERROR: INICIALIZACIÓN BLINDADA
# =====================================================================
if "secreto_lat" not in st.session_state:
    st.session_state["secreto_lat"] = 4.1420  
if "secreto_lon" not in st.session_state:
    st.session_state["secreto_lon"] = -73.6266
if "radar_estado" not in st.session_state:
    st.session_state["radar_estado"] = "INICIANDO"
if "pista_direccion" not in st.session_state:
    st.session_state["pista_direccion"] = "¡Haz tu primer escaneo para activar la brújula!"
if "lista_pasos" not in st.session_state:
    st.session_state["lista_pasos"] = []
if "jugador_lat" not in st.session_state:
    st.session_state["jugador_lat"] = 4.1440  
if "jugador_lon" not in st.session_state:
    st.session_state["jugador_lon"] = -73.6246
if "revelar_truco" not in st.session_state:
    st.session_state["revelar_truco"] = False

# =====================================================================
# LETRERO GIGANTE EN EL CENTRO DE LA PANTALLA
# =====================================================================
st.markdown("## 📡 ESTADO DEL RADAR Y PISTAS:")
col_radar, col_pista = st.columns(2)

with col_radar:
    if st.session_state["radar_estado"] == "GANASTE":
        st.success("# 🏆 ¡GANASTE!")
    elif st.session_state["radar_estado"] == "CALIENTE":
        st.warning("# 🔥 CALIENTE")
    elif st.session_state["radar_estado"] == "FRIO":
        st.error("# ❄️ FRÍO")
    else:
        st.info("# 💡 ¡Mueve tu pin y busca!")

with col_pista:
    if st.session_state["radar_estado"] == "GANASTE":
        st.success("# 🎯 ¡LLEGASTE!")
    else:
        st.info(f"# 🧭 {st.session_state['pista_direccion']}")

st.markdown("---")

# =====================================================================
# CONTROLES Y MAPA VISIBLE
# =====================================================================
col_izq, col_der = st.columns(2)

with col_izq:
    st.markdown("### 👑 Controles del Jugador 1 (Esconder)")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        if st.button("🔼 Esconder al Norte"): st.session_state["secreto_lat"] += 0.002
    with c2:
        if st.button("🔽 Esconder al Sur"): st.session_state["secreto_lat"] -= 0.002
    with c3:
        if st.button("▶️ Esconder al Este"): st.session_state["secreto_lon"] += 0.002
    with c4:
        if st.button("◀️ Esconder al Oeste"): st.session_state["secreto_lon"] -= 0.002
        
    st.markdown("### 🕵️‍♂️ Controles del Jugador 2 (Buscar)")
    b1, b2, b3, b4 = st.columns(4)
    with b1:
        if st.button("🔼 Caminar al Norte"): st.session_state["jugador_lat"] += 0.002
    with b2:
        if st.button("🔽 Caminar al Sur"): st.session_state["jugador_lat"] -= 0.002
    with b3:
        if st.button("▶️ Caminar al Este"): st.session_state["jugador_lon"] += 0.002
    with b4:
        if st.button("◀️ Caminar al Oeste"): st.session_state["jugador_lon"] -= 0.002

with col_der:
    st.markdown("### 🗺️ Mapa de Villavicencio")
    
    if st.session_state["revelar_truco"]:
        puntos = [
            {"lat": st.session_state["jugador_lat"], "lon": st.session_state["jugador_lon"], "Tipo": "Tu Radar"},
            {"lat": st.session_state["secreto_lat"], "lon": st.session_state["secreto_lon"], "Tipo": "Tesoro Oculto"}
        ]
        df_mapa = pd.DataFrame(puntos)
    else:
        df_mapa = pd.DataFrame([{"lat": st.session_state["jugador_lat"], "lon": st.session_state["jugador_lon"]}])
        
    st.map(df_mapa, latitude="lat", longitude="lon", zoom=14)
    
    if st.button("🛰️ Escanear Posición Actual Real", use_container_width=True):
        lat_j = st.session_state["jugador_lat"]
        lon_j = st.session_state["jugador_lon"]
        lat_s = st.session_state["secreto_lat"]
        lon_s = st.session_state["secreto_lon"]
        
        dist = ((lat_j - lat_s)**2 + (lon_j - lon_s)**2)**0.5
        
        if dist < 0.0025:
            st.session_state["radar_estado"] = "GANASTE"
            st.balloons()
        elif dist < 0.006:
            st.session_state["radar_estado"] = "CALIENTE"
        else:
            st.session_state["radar_estado"] = "FRIO"
            
        pista_lat = ""
        pista_lon = ""
        
        if lat_s > lat_j + 0.0005:
            pista_lat = "Norte"
        elif lat_s < lat_j - 0.0005:
            pista_lat = "Sur"
            
        if lon_s > lon_j + 0.0005:
            pista_lon = "Este"
        elif lon_s < lon_j - 0.0005:
            pista_lon = "Oeste"
            
        if pista_lat and pista_lon:
            st.session_state["pista_direccion"] = f"Muévete al {pista_lat}-{pista_lon}"
        elif pista_lat or pista_lon:
            st.session_state["pista_direccion"] = f"Camina hacia el {pista_lat}{pista_lon}"
        else:
            st.session_state["pista_direccion"] = "¡Estás encima del objetivo!"

        st.session_state["lista_pasos"].append({
            "Latitud": lat_j,
            "Longitud": lon_j,
            "Resultado": st.session_state["radar_estado"],
            "Pista Dada": st.session_state["pista_direccion"]
        })
        st.rerun()

# =====================================================================
# SECCIÓN DE AYUDA PARA CLASE Y CONSOLA
# =====================================================================
st.markdown("---")
c_aux1, c_aux2 = st.columns(2)

with c_aux1:
    st.markdown("### 🛠️ Herramientas de Clase")
    if st.button("👁️ Revelar / Ocultar Escondite Secreto (Hack Profesor)"):
        st.session_state["revelar_truco"] = not st.session_state["revelar_truco"]
        st.rerun()

with c_aux2:
    if st.button("🔄 Reiniciar Partida Completa", use_container_width=True):
        st.session_state.clear()
        st.rerun()

st.markdown("---")
st.subheader("📊 Consola del Servidor (Simulación Base de Datos)")
if st.session_state["lista_pasos"]:
    st.dataframe(pd.DataFrame(st.session_state["lista_pasos"]), use_container_width=True)
else:
    st.info("No hay registros todavía. ¡Dale a Escanear!")
