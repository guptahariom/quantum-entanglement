
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

qc = QuantumCircuit(2, 2)
qc.h(0)
qc.cx(0, 1)
qc.measure([0, 1], [0, 1])


print(qc.draw())
sampler =StatevectorSampler()
job = sampler.run([qc], shots=1000)
print(job.result()[0].data.c.get_counts())

