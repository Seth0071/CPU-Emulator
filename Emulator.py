# Einfacher Emulator mit benutzerdefinierter Sprache

A = 0
B = 0
C = 0
IP = 0  # Instruction Pointer
VARS = {}  # Benannte Variablen

def parse_line(line):
    return line.strip().split()

def read_code():
    try:
        with open("CODE.txt", "r", encoding="utf-8") as f:
            return f.readlines()
    except FileNotFoundError:
        print("Datei nicht gefunden.")
        return []

def get_input_value():
    key = input("Eingabe (W/A/S/D/E): ").upper()
    mapping = {'W': 1, 'A': 2, 'S': 3, 'D': 4, 'E': 5}
    return mapping.get(key, 0)

def run_emulator():
    global A, B, C, IP, VARS
    code = read_code()
    running = True

    while IP < len(code) and running:
        tokens = parse_line(code[IP])
        if not tokens:
            IP += 1
            continue

        cmd = tokens[0]

        if cmd == "SET" and len(tokens) == 3:
            reg, val = tokens[1], int(tokens[2])
            if reg == "A":
                A = val
            elif reg == "B":
                B = val
            IP += 1

        elif cmd == "VAR" and len(tokens) == 3:
            val, name = int(tokens[1]), tokens[2]
            VARS[name] = val
            IP += 1

        elif cmd == "MOVE" and len(tokens) == 4 and tokens[2].upper() == "TO":
            src, dest = tokens[1], tokens[3]
            if src in VARS:
                val = VARS[src]
                if dest == "A":
                    A = val
                elif dest == "B":
                    B = val
                else:
                    VARS[dest] = val
            else:
                print(f"Variable '{src}' nicht gefunden.")
            IP += 1

        elif cmd == "ADD":
            C = A + B
            IP += 1

        elif cmd == "SUB":
            C = A - B
            IP += 1

        elif cmd == "OUT" and len(tokens) == 2:
            target = tokens[1]
            if target == "A":
                print(f"Ausgabe A: {A}")
            elif target == "B":
                print(f"Ausgabe B: {B}")
            elif target == "C":
                print(f"Ausgabe C: {C}")
            elif target in VARS:
                print(f"Ausgabe {target}: {VARS[target]}")
            else:
                print(f"Unbekanntes Ausgabeelement: {target}")
            IP += 1


        elif cmd == "JMP" and len(tokens) == 3:
            addr = int(tokens[1]) - 1
            cond = tokens[2]
            jump = False
            if cond == "-":
                jump = True
            elif cond == "=" and A == B:
                jump = True
            elif cond == "<" and A < B:
                jump = True
            elif cond == ">" and A > B:
                jump = True
            IP = addr if jump else IP + 1

        elif cmd == "IN" and len(tokens) == 2:
            reg = tokens[1]
            val = get_input_value()
            if reg == "A":
                A = val
            elif reg == "B":
                B = val
            IP += 1

        elif cmd == "END":
            print("Programm angehalten.")
            running = False
            IP += 1

        else:
            print(f"Unbekannter Befehl in Zeile {IP + 1}: {code[IP].strip()}")
            IP += 1

    # Nach dem Ende: Zustand anzeigen und offen halten
    print("\n📦 Endzustand:")
    print(f"A = {A}, B = {B}, C = {C}")
    print(f"Variablen: {VARS}")
    input("\nDrücke Enter zum Beenden...")

# Starte den Emulator
run_emulator()
