# IEEE 69-Bus Voltage Stability Assessment and Reactive Power Compensation

## Project Overview

This project performs voltage stability assessment and reactive power compensation on the IEEE 69-bus radial distribution network using Python and pandapower.

The main objective is to identify weak branches in the distribution network using a Voltage Stability Index (VSI) and improve the voltage stability through shunt capacitor compensation.

The study compares the base-case and compensated network conditions using branch-wise VSI values and bus voltage profiles.

## Objectives

- Model the IEEE 69-bus radial distribution network.
- Perform base-case load flow analysis using the Backward/Forward Sweep (BFSW) algorithm.
- Calculate the Voltage Stability Index (VSI) for each distribution branch.
- Identify the branch with the minimum VSI and its receiving-end bus.
- Install shunt capacitor compensation at the selected bus.
- Determine the maximum feasible compensation under specified operating constraints.
- Compare base-case and compensated VSI values.
- Evaluate bus voltage profile improvement after compensation.

## Software and Libraries

- Python
- Pandapower
- NumPy
- Pandas
- Matplotlib

## Network Configuration

| Parameter | Description |
|---|---|
| Test System | IEEE 69-Bus Radial Distribution Network |
| Number of Buses | 69 |
| Number of Branches | 68 |
| Nominal Voltage | 12.66 kV |
| Frequency | 50 Hz |
| Slack Bus | Bus 1 |
| Load Flow Algorithm | Backward/Forward Sweep |
| Compensation Device | Shunt Capacitor |

## Methodology

### 1. Network Modelling

The IEEE 69-bus radial distribution network is modelled in pandapower by defining buses, loads, line impedances and current ratings.

### 2. Base-Case Load Flow

The base-case load flow is performed using the BFSW algorithm to obtain bus voltage magnitudes and branch power-flow results.

### 3. Voltage Stability Index Calculation

A branch-wise VSI is calculated using the selected VSI formulation:

\[
VSI_{ij}=V_i^4-4(P_jX_{ij}-Q_jR_{ij})V_i^2
-4(P_jR_{ij}+Q_jX_{ij})^2
\]

Where:

- \(V_i\): Sending-end bus voltage in per unit.
- \(P_j\): Receiving-end active power in per unit.
- \(Q_j\): Receiving-end reactive power in per unit.
- \(R_{ij}\): Branch resistance in per unit.
- \(X_{ij}\): Branch reactance in per unit.

The branch with the minimum VSI is identified as the weakest branch according to the selected index.

### 4. Reactive Power Compensation

A shunt capacitor is installed at the receiving-end bus of the minimum-VSI branch.

The capacitor rating is increased in 0.1 MVAr steps. Each compensation level is evaluated using load flow analysis.

The simulation checks the following operating constraints:

- Maximum bus voltage: 1.05 p.u.
- Minimum bus voltage: 0.95 p.u.
- Maximum line loading: 100%.

The last feasible compensation level is retained.

### 5. Performance Comparison

The base-case and compensated network conditions are compared using:

- Branch-wise Voltage Stability Index.
- Bus voltage magnitude profile.
- Maximum feasible capacitor compensation.

## Results and Visualisation

The project generates the following comparisons:

### Base Case vs Compensated VSI

The branch-wise VSI values are compared to evaluate the impact of shunt capacitor compensation on voltage stability.

### Base Case vs Compensated Voltage Profile

The voltage magnitude of all 69 buses is compared to observe voltage improvement after reactive power injection.

![Base Case vs Compensated Results](Comparision_graph.png)

## Project Structure

```text
IEEE-69-Bus-Voltage-Stability-and-Reactive-Power-Compensation/
│
├── main.py
├── VSI_Base_List.csv
├── VSI_Compensated_List.csv
├── Comparision_graph.png
└── README.md
```

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/SRIRAAM10/IEEE-69-Bus-Voltage-Stability-and-Reactive-Power-Compensation.git
```

2. Install the required libraries:

```bash
pip install pandapower numpy pandas matplotlib
```

3. Run the Python program:

```bash
python main.py
```

4. View the generated VSI results, voltage profiles and CSV output files.

## Key Learning Outcomes

- Radial distribution network modelling.
- Backward/Forward Sweep load flow analysis.
- Voltage stability assessment using branch-wise VSI.
- Identification of weak branches and buses.
- Shunt capacitor-based reactive power compensation.
- Operating constraint evaluation.
- Python-based power-system simulation and visualisation.

## Future Improvements

- Compare compensation at multiple candidate buses.
- Determine optimal capacitor placement and rating using an objective function.
- Perform distribution network power loss analysis before and after compensation.
- Compare different voltage stability indices.
- Investigate distributed generation integration and its impact on voltage stability.

## Author

**Sriraam**

Electrical and Electronics Engineering Graduate

Interested in Power System Planning, Distribution Network Analysis, Renewable Energy Integration and Power System Studies.
