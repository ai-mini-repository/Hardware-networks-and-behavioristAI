"""Lab 404 - minimal Little Man Computer (LMC) interpreter.

Runs the addition program from Module 04, Lab 8.1, and the same program
without STA 99, and prints a trace of every instruction.

Usage:  python3 lmc.py 14 28        (any two whole numbers)
"""
import sys

ADD_PROGRAM = [901, 399, 901, 199, 902, 0]      # INP, STA 99, INP, ADD 99, OUT, HLT
NO_STA_PROGRAM = [901, 901, 199, 902, 0]        # the same program without STA 99


def run(program, inputs):
    mem = program + [0] * (100 - len(program))   # 100 mailboxes, 00-99
    acc, pc, inputs, outputs = 0, 0, list(inputs), []
    print("PC  IR   instruction   ACC   note")
    while True:
        ir = mem[pc]                              # fetch
        op, addr = ir // 100, ir % 100            # decode
        here = pc
        pc += 1
        if ir == 0:
            print(f"{here:02d}  {ir:03d}  HLT           {acc:<4}  stop")
            return outputs
        if ir == 901:                             # execute
            acc = inputs.pop(0)
            text, note = "INP", f"input {acc}"
        elif ir == 902:
            outputs.append(acc)
            text, note = "OUT", f"OUTPUT -> {acc}"
        elif op == 1:
            acc += mem[addr]
            text, note = f"ADD {addr:02d}", f"+ mailbox {addr} ({mem[addr]})"
        elif op == 2:
            acc -= mem[addr]
            text, note = f"SUB {addr:02d}", f"- mailbox {addr} ({mem[addr]})"
        elif op == 3:
            mem[addr] = acc
            text, note = f"STA {addr:02d}", f"mailbox {addr} = {acc}"
        elif op == 5:
            acc = mem[addr]
            text, note = f"LDA {addr:02d}", f"ACC = mailbox {addr}"
        else:
            raise ValueError(f"instruction {ir:03d} is not used in this lab")
        print(f"{here:02d}  {ir:03d}  {text:<12}  {acc:<4}  {note}")


if __name__ == "__main__":
    a, b = (int(x) for x in sys.argv[1:3]) if len(sys.argv) >= 3 else (14, 28)
    print(f"== Addition program, inputs {a} and {b}")
    print("Outputs:", run(ADD_PROGRAM, [a, b]))
    print(f"\n== Same program WITHOUT STA 99, inputs {a} and {b}")
    print("Outputs:", run(NO_STA_PROGRAM, [a, b]))
