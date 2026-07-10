# Virtual Electrical Machines Laboratory

**Department of Electrical and Electronics Engineering**

This web application serves as a production-quality Virtual Electrical Machines Laboratory designed for students and researchers. It facilitates virtual testing and characterization of electrical machines, specifically focusing on alternators and transformers.

## Features

- **Experiment 9: Voltage Regulation of Alternator by EMF and MMF Methods**
  - Interactive Open Circuit Characteristic (OCC) and Short Circuit Characteristic (SCC) curves.
  - Step-by-step mathematical calculations showing formula, substitutions, and intermediate values.
  - Vector phasor diagrams for lagging, leading, and unity power factors.
  - Verification with copyable MATLAB scripts.

- **Experiment 13: Determination of Transformer Equivalent Circuit from OC and SC Tests**
  - Shunt parameter computations (\(R_c\), \(X_m\)) and series parameter computations (\(R_{eq}\), \(X_{eq}\)).
  - Step-by-step efficiency and voltage regulation calculations.
  - Plotting curves for Efficiency vs Load, Regulation vs Power Factor, and loss comparison charts.
  - Interactive SVG-based equivalent circuit diagram updating in real-time.

- **Data Management**
  - Save and load experimental readings directly in the browser using local storage.
  - Upload experimental data via CSV or download CSV templates for spreadsheet workflows.
  - High-fidelity printing layout for compiling lab reports and exporting as PDF.

## Engineering Formulas

### Alternator Regulation
- Phase Voltage: \(V_{ph} = V_{rated} / \sqrt{3}\)
- Synchronous Reactance: \(X_s = \sqrt{Z_s^2 - R_a^2}\)
- Generated EMF (EMF Method): \(E_0 = \sqrt{(V_{ph}\cos\phi + I_a R_a)^2 + (V_{ph}\sin\phi \pm I_a X_s)^2}\)
- Resultant Field Current (MMF Method): \(I_f = \sqrt{I_{f1}^2 + I_{f2}^2 \pm 2 I_{f1} I_{f2} \sin\phi}\)

### Transformer Equivalent Circuit
- Core Resistance: \(R_c = V_{oc} / I_c = V_{oc}^2 / W_{oc}\)
- Magnetizing Reactance: \(X_m = V_{oc} / I_m\)
- Equivalent Impedance: \(Z_{eq} = V_{sc} / I_{sc}\)
- Equivalent Resistance: \(R_{eq} = W_{sc} / I_{sc}^2\)
- Efficiency: \(\eta\% = \frac{x \cdot S \cdot \cos\phi}{x \cdot S \cdot \cos\phi + W_{oc} + x^2 \cdot W_{cu,fl}} \times 100\)

## Run Locally

To start the development server, run the following commands in the project directory:

```bash
# Install dependencies
npm install

# Start local server
npm run dev

# Build for production
npm run build
```
