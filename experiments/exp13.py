import streamlit as st
import numpy as np
import plotly.graph_objects as go
import pandas as pd

def render():
    st.title("Experiment 13: Transformer Equivalent Circuit")
    st.markdown("### from Open Circuit and Short Circuit Tests")
    
    tab1, tab2, tab3 = st.tabs(["Inputs & Readings", "Calculations", "Plots"])
    
    with tab1:
        st.subheader("Transformer Ratings")
        col1, col2, col3 = st.columns(3)
        with col1:
            rating_va = st.number_input("Rating (VA)", value=1000.0)
            v_primary = st.number_input("Primary Voltage (V)", value=230.0)
        with col2:
            v_secondary = st.number_input("Secondary Voltage (V)", value=115.0)
            load_pct = st.number_input("Load Percentage (%)", value=100.0, min_value=0.0, max_value=125.0)
        with col3:
            pf = st.number_input("Power Factor", value=0.8, min_value=0.1, max_value=1.0)
            
        st.markdown("---")
        
        col_oc, col_sc = st.columns(2)
        with col_oc:
            st.subheader("Open Circuit Test (LV Side)")
            v_oc = st.number_input("Voc (V)", value=115.0)
            i_oc = st.number_input("Ioc (A)", value=0.4)
            w_oc = st.number_input("Woc (W)", value=15.0)
            
        with col_sc:
            st.subheader("Short Circuit Test (HV Side)")
            v_sc = st.number_input("Vsc (V)", value=12.0)
            i_sc = st.number_input("Isc (A)", value=4.34)
            w_sc = st.number_input("Wsc (W)", value=45.0)
            
    with tab2:
        st.subheader("Equivalent Circuit Parameters")
        
        try:
            # OC Calculations
            st.markdown("#### From OC Test (Shunt Branch)")
            cos_phi_0 = w_oc / (v_oc * i_oc)
            sin_phi_0 = np.sqrt(1 - cos_phi_0**2)
            i_c = i_oc * cos_phi_0
            i_m = i_oc * sin_phi_0
            r_c = v_oc / i_c if i_c > 0 else 0
            x_m = v_oc / i_m if i_m > 0 else 0
            
            st.latex(rf"\cos\phi_0 = \frac{{W_{{oc}}}}{{V_{{oc}} I_{{oc}}}} = {cos_phi_0:.4f}")
            st.latex(rf"I_c = I_{{oc}} \cos\phi_0 = {i_c:.4f}\text{{ A}}, \quad I_m = I_{{oc}} \sin\phi_0 = {i_m:.4f}\text{{ A}}")
            st.latex(rf"R_c = \frac{{V_{{oc}}}}{{I_c}} = {r_c:.2f}\text{{ }\Omega}, \quad X_m = \frac{{V_{{oc}}}}{{I_m}} = {x_m:.2f}\text{{ }\Omega}")
            
            # SC Calculations
            st.markdown("#### From SC Test (Series Branch)")
            z_eq = v_sc / i_sc if i_sc > 0 else 0
            r_eq = w_sc / (i_sc**2) if i_sc > 0 else 0
            x_eq = np.sqrt(z_eq**2 - r_eq**2) if z_eq > r_eq else 0
            
            st.latex(rf"Z_{{eq}} = \frac{{V_{{sc}}}}{{I_{{sc}}}} = {z_eq:.4f}\text{{ }\Omega}")
            st.latex(rf"R_{{eq}} = \frac{{W_{{sc}}}}{{I_{{sc}}^2}} = {r_eq:.4f}\text{{ }\Omega}")
            st.latex(rf"X_{{eq}} = \sqrt{{Z_{{eq}}^2 - R_{{eq}}^2}} = {x_eq:.4f}\text{{ }\Omega}")
            
            # Efficiency
            st.markdown("#### Efficiency Calculation")
            x = load_pct / 100.0
            output_power = x * rating_va * pf
            cu_loss_at_x = (x**2) * w_sc
            total_loss = w_oc + cu_loss_at_x
            efficiency = (output_power / (output_power + total_loss)) * 100 if (output_power + total_loss) > 0 else 0
            
            st.latex(rf"\text{{Output Power}} = x \cdot S \cdot \cos\phi = {x:.2f} \times {rating_va} \times {pf} = {output_power:.2f}\text{{ W}}")
            st.latex(rf"\text{{Total Losses}} = W_{{core}} + x^2 W_{{cu}} = {w_oc} + {cu_loss_at_x:.2f} = {total_loss:.2f}\text{{ W}}")
            st.latex(rf"\eta\% = \frac{{{output_power:.2f}}}{{{output_power:.2f} + {total_loss:.2f}}} \times 100 = {efficiency:.2f}\%")
            
            # Regulation
            st.markdown("#### Voltage Regulation")
            # Calculate full load current on HV side
            i_fl = rating_va / v_primary
            # I at given load fraction x
            i_load = x * i_fl
            v_drop_lag = i_load * (r_eq * pf + x_eq * np.sqrt(1 - pf**2))
            reg_pct_lag = (v_drop_lag / v_primary) * 100
            st.latex(rf"\% \text{{Reg (Lagging)}} = \frac{{I (R_{{eq}}\cos\phi + X_{{eq}}\sin\phi)}}{{V_1}} \times 100 = {reg_pct_lag:.2f}\%")
            
        except Exception as e:
            st.error(f"Error in calculations: {e}")
            
    with tab3:
        st.subheader("Efficiency vs Load Curve")
        
        load_fractions = np.linspace(0, 1.25, 50)
        eff_vals = []
        for lf in load_fractions:
            p_out = lf * rating_va * pf
            p_loss = w_oc + (lf**2) * w_sc
            eff = (p_out / (p_out + p_loss)) * 100 if (p_out + p_loss) > 0 else 0
            eff_vals.append(eff)
            
        fig_eff = go.Figure()
        fig_eff.add_trace(go.Scatter(x=load_fractions*100, y=eff_vals, mode='lines', name='Efficiency', line=dict(color='green')))
        
        fig_eff.update_layout(
            title="Efficiency vs Load Percentage",
            xaxis_title="Load (%)",
            yaxis_title="Efficiency (%)"
        )
        st.plotly_chart(fig_eff, use_container_width=True)
