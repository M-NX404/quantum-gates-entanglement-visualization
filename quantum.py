from qiskit import QuantumRegister
from qiskit import ClassicalRegister
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
from qiskit.visualization import plot_bloch_multivector
from qiskit.visualization import plot_state_qsphere
from matplotlib import pyplot as plt
from qiskit.quantum_info import Statevector

qr = QuantumRegister(3)
cr = ClassicalRegister(3)
qc = QuantumCircuit(qr, cr)
qc.x(qr[0])
qc.y(qr[1])
qc.z(qr[2])
qc.cx(qr[0], qr[1])
qc.cx(qr[1], qr[2])
qc.h(qr[1])
qc.barrier(qr)
sv1 = Statevector(qc)
qc.measure(qr, cr)
qc.draw('mpl')

sim = AerSimulator(shots=2048)
job = sim.run(qc)
res = job.result()
out = res.get_counts()
print(out)
plot_histogram(out)
plot_bloch_multivector(sv1)  #blochsphere for one qubit
plot_state_qsphere(sv1)  #qsphere for more than one qubits
plt.show()
