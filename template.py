"""Auto-generated template for qaoa-maxcut.

Migrated to four-axis model. QASM inlined so the sandbox (no file/network
access) can execute it without reading circuit.qasm at runtime.
"""


_QASM = "OPENQASM 2.0;\ninclude \"qelib1.inc\";\n// QAOA p=1 for MaxCut on 4-cycle: nodes {0,1,2,3}, edges {01,12,23,30}\n// gamma=0.5, beta=0.3 (example parameters; classical optimiser should tune these)\nqreg q[4];\ncreg c[4];\n// Initial state: uniform superposition\nh q[0]; h q[1]; h q[2]; h q[3];\n// Phase separator: exp(-i*gamma/2 * ZZ) on each edge\n// Edge (0,1)\ncx q[0],q[1]; rz(0.5) q[1]; cx q[0],q[1];\n// Edge (1,2)\ncx q[1],q[2]; rz(0.5) q[2]; cx q[1],q[2];\n// Edge (2,3)\ncx q[2],q[3]; rz(0.5) q[3]; cx q[2],q[3];\n// Edge (3,0)\ncx q[3],q[0]; rz(0.5) q[0]; cx q[3],q[0];\n// Mixing operator: exp(-i*beta * X) = Rx(2*beta) on each qubit\nrx(0.6) q[0]; rx(0.6) q[1]; rx(0.6) q[2]; rx(0.6) q[3];\nmeasure q[0] -> c[0];\nmeasure q[1] -> c[1];\nmeasure q[2] -> c[2];\nmeasure q[3] -> c[3];\n"


class AlgorithmTemplate:

    def build(self, input_data, ctx):
        return {
            "type": "circuit",
            "qasm_code": _QASM,
        }

    def interpret(self, raw_result, input_data):
        counts = raw_result.get("counts", {})
        total = sum(counts.values()) or 1
        probabilities = {state: c / total for state, c in counts.items()}
        return {
            "counts": counts,
            "probabilities": probabilities,
            "total_shots": total,
        }
