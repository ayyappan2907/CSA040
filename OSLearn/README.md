# OSLearn – Interactive OS Algorithm Trainer

OSLearn is an interactive educational web application designed to help students visualize, practice, and compare core Operating Systems algorithms through an intuitive, unified interface.

Built using **Python** and **Streamlit**.

---

## 🚀 Key Modules & Algorithms

### 1. 🖥️ Process Scheduling
- **FCFS** (First Come First Served)
- **SJF** (Shortest Job First – Non-Preemptive)
- **Round Robin** (with configurable Time Quantum)
- Interactive Gantt chart visualization
- Detailed calculation table (Arrival, Burst, Finish, Waiting Time, Turnaround Time)
- Side-by-side comparative bar chart highlighting optimal metrics

### 2. 📄 Memory Management (Page Replacement)
- **FIFO** (First-In First-Out)
- **LRU** (Least Recently Used)
- Step-by-step frame allocation trace table with color-coded status (Hits & Page Faults)
- Real-time fault rate calculation and comparative performance charts

### 3. 💾 Disk Scheduling
- **FCFS** (First Come First Served)
- **SSTF** (Shortest Seek Time First)
- **SCAN** (LOOK variant with configurable initial direction)
- Step-by-step seek sequence breakdown
- Head movement path chart and comparative total seek distance analysis

---

## 🛠️ Installation & Setup

1. **Clone the repository / branch:**
   `ash
   git clone https://github.com/ayyappan2907/CSA0404.git
   cd CSA0404
   `

2. **Install dependencies:**
   `ash
   pip install -r requirements.txt
   `

3. **Run the Streamlit app:**
   `ash
   streamlit run app.py
   `

4. Open your browser at http://localhost:8501.

---

## 🧪 Sample Test Cases
Each module includes 3 built-in sample presets for instant demonstration and verification against standard textbook results.

---

## 🌟 Responsible Computing Considerations
- **Transparency:** Intermediate states (Gantt intervals, step-by-step frame contents, sequential seek order) are explicitly displayed.
- **Reproducibility:** Pure deterministic algorithm implementations ensure consistent and repeatable results.
- **Educational Ethics:** Textbook-standard implementations highlight standard trade-offs (e.g. convoy effect, starvation risks, Belady's anomaly) to facilitate conceptual learning.
