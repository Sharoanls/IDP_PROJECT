import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

def render():
    st.title("Experiment 9: Voltage Regulation of Alternator")
    st.markdown("### by EMF and MMF Methods")
    
    st.write("""
    This experiment determines the voltage regulation of a 3-phase alternator using two methods:
    1. Synchronous Impedance (EMF) Method
    2. Ampere-Turn (MMF) Method
    """)
    
    tab1, tab2, tab3 = st.tabs(["Inputs & Readings", "Calculations", "Plots & Phasors"])
    
    with tab1:
        st.subheader("Machine Ratings")
        col1, col2, col3 = st.columns(3)
        with col1:
            v_rated = st.number_input("Rated Line Voltage (V)", value=415.0)
            i_rated = st.number_input("Rated Line Current (A)", value=4.2)
        with col2:
            pf = st.number_input("Power Factor", value=0.8, min_value=0.1, max_value=1.0)
            ra = st.number_input("Armature Resistance Ra (Ω/phase)", value=2.5)
        with col3:
            load_type = st.selectbox("Load Type", ["Lagging", "Leading", "Unity"])
            
        st.subheader("Open Circuit Characteristics (OCC)")
        if 'occ_data' not in st.session_state:
            st.session_state.occ_data = pd.DataFrame({
                "Field Current If (A)": [0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2],
                "Line Voltage Voc (V)": [0.0, 150.0, 280.0, 380.0, 440.0, 480.0, 500.0]
            })
        st.session_state.occ_data = st.data_editor(st.session_state.occ_data, num_rows="dynamic", key="occ_editor")

        st.subheader("Short Circuit Characteristics (SCC)")
        if 'scc_data' not in st.session_state:
            st.session_state.scc_data = pd.DataFrame({
                "Field Current If (A)": [0.0, 0.2, 0.4, 0.6, 0.8],
                "SC Current Isc (A)": [0.0, 1.5, 3.0, 4.5, 6.0]
            })
        st.session_state.scc_data = st.data_editor(st.session_state.scc_data, num_rows="dynamic", key="scc_editor")
        
    with tab2:
        st.subheader("Step-by-Step Calculations")
        
        # Phase Voltage
        vph = v_rated / np.sqrt(3)
        iph = i_rated
        
        st.latex(rf"V_{{ph}} = \frac{{{v_rated}}}{{\sqrt{{3}}}} = {vph:.2f}\text{{ V}}")
        
        # Calculate Zs from OCC/SCC at same If (e.g. If = 0.6)
        try:
            # simple interpolation for Zs
            if_test = 0.6
            voc_line = np.interp(if_test, st.session_state.occ_data.iloc[:,0], st.session_state.occ_data.iloc[:,1])
            isc_test = np.interp(if_test, st.session_state.scc_data.iloc[:,0], st.session_state.scc_data.iloc[:,1])
            voc_ph = voc_line / np.sqrt(3)
            zs = voc_ph / isc_test if isc_test > 0 else 0
            xs = np.sqrt(zs**2 - ra**2) if zs > ra else 0
            
            st.markdown(f"**Synchronous Impedance calculation (at If={if_test}A)**")
            st.latex(rf"Z_s = \frac{{V_{{oc(ph)}}}}{{I_{{sc}}}} = \frac{{{voc_ph:.2f}}}{{{isc_test:.2f}}} = {zs:.2f}\text{{ }\Omega}")
            st.latex(rf"X_s = \sqrt{{Z_s^2 - R_a^2}} = \sqrt{{{zs:.2f}^2 - {ra}^2}} = {xs:.2f}\text{{ }\Omega}")
            
            # EMF Method Calculation
            st.markdown("#### EMF Method")
            cos_phi = pf
            sin_phi = np.sqrt(1 - pf**2)
            
            if load_type == "Lagging":
                e0_sq = (vph * cos_phi + iph * ra)**2 + (vph * sin_phi + iph * xs)**2
            elif load_type == "Leading":
                e0_sq = (vph * cos_phi + iph * ra)**2 + (vph * sin_phi - iph * xs)**2
            else: # Unity
                e0_sq = (vph + iph * ra)**2 + (iph * xs)**2
                
            e0 = np.sqrt(e0_sq)
            reg_emf = ((e0 - vph) / vph) * 100
            
            st.latex(rf"E_0 = \sqrt{{(V_{{ph}}\cos\phi + I_a R_a)^2 + (V_{{ph}}\sin\phi \pm I_a X_s)^2}} = {e0:.2f}\text{{ V}}")
            st.latex(rf"\text{{Regulation (EMF)}} = \frac{{{e0:.2f} - {vph:.2f}}}{{{vph:.2f}}} \times 100 = {reg_emf:.2f}\%")
            
            # MMF Method Calculation
            st.markdown("#### MMF Method")
            # If1: field current for rated Vph on OCC
            if1 = np.interp(v_rated, st.session_state.occ_data.iloc[:,1], st.session_state.occ_data.iloc[:,0])
            # If2: field current for rated Isc on SCC
            if2 = np.interp(i_rated, st.session_state.scc_data.iloc[:,1], st.session_state.scc_data.iloc[:,0])
            
            if load_type == "Lagging":
                if_res = np.sqrt(if1**2 + if2**2 + 2 * if1 * if2 * sin_phi)
            elif load_type == "Leading":
                if_res = np.sqrt(if1**2 + if2**2 - 2 * if1 * if2 * sin_phi)
            else:
                if_res = np.sqrt(if1**2 + if2**2)
                
            e0_mmf_line = np.interp(if_res, st.session_state.occ_data.iloc[:,0], st.session_state.occ_data.iloc[:,1])
            e0_mmf_ph = e0_mmf_line / np.sqrt(3)
            reg_mmf = ((e0_mmf_ph - vph) / vph) * 100
            
            st.latex(rf"I_{{f1}} \text{{ (for rated V)}} = {if1:.2f}\text{{ A}}, \quad I_{{f2}} \text{{ (for rated I)}} = {if2:.2f}\text{{ A}}")
            st.latex(rf"I_{{f(res)}} = \sqrt{{I_{{f1}}^2 + I_{{f2}}^2 \pm 2 I_{{f1}} I_{{f2}} \sin\phi}} = {if_res:.2f}\text{{ A}}")
            st.latex(rf"E_{{0(MMF)}} \text{{ (from OCC at }} I_{{f(res)}}) = {e0_mmf_ph:.2f}\text{{ V}}")
            st.latex(rf"\text{{Regulation (MMF)}} = \frac{{{e0_mmf_ph:.2f} - {vph:.2f}}}{{{vph:.2f}}} \times 100 = {reg_mmf:.2f}\%")
            
        except Exception as e:
            st.error(f"Error in calculations: {e}. Please ensure OCC and SCC data have valid ranges.")
            
    with tab3:
        st.subheader("Characteristics Curves (OCC & SCC)")
        
        fig = go.Figure()
        
        # OCC Curve
        fig.add_trace(go.Scatter(
            x=st.session_state.occ_data.iloc[:,0], 
            y=st.session_state.occ_data.iloc[:,1],
            mode='lines+markers',
            name='OCC (Line Voltage V)',
            yaxis='y1'
        ))
        
        # SCC Curve
        fig.add_trace(go.Scatter(
            x=st.session_state.scc_data.iloc[:,0], 
            y=st.session_state.scc_data.iloc[:,1],
            mode='lines+markers',
            name='SCC (Short Circuit Current A)',
            yaxis='y2'
        ))
        
        fig.update_layout(
            title="Open Circuit and Short Circuit Characteristics",
            xaxis_title="Field Current If (A)",
            yaxis=dict(title="Line Voltage (V)", color="blue"),
            yaxis2=dict(title="SC Current (A)", color="red", overlaying="y", side="right"),
            legend=dict(x=0.1, y=0.9)
        )
        
        st.plotly_chart(fig, use_container_width=True)
