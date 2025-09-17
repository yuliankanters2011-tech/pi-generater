import mpmath
import keyboard
import time

def bereken_pi(dps):
    mpmath.mp.dps = dps
    return mpmath.nstr(mpmath.pi, dps)

def sla_op(bestandspad, waarde):
    with open(bestandspad, "w") as bestand:
        bestand.write(waarde)
    print(f"\n✅ Resultaat opgeslagen in '{bestandspad}'.")

def wacht_op_start():
    print("📢 Instructies:")
    print("Druk op 'spatie' om te starten met berekenen.")
    print("Druk op 'spatie' om te pauzeren/hervatten.")
    print("Druk op 'e' om het huidige resultaat op te slaan en te stoppen.\n")

    while True:
        if keyboard.is_pressed(" "):
            print("🚀 Berekening gestart!\n")
            time.sleep(0.5)  # Voorkom dubbele triggers
            break

def main():
    bestandspad = "pi_resultaat.txt"
    precisie = 10
    gepauzeerd = False

    wacht_op_start()

    while True:
        if keyboard.is_pressed(" "):
            gepauzeerd = not gepauzeerd
            status = "⏸ Gepauzeerd..." if gepauzeerd else "▶️ Hervat!"
            print(f"\n{status}")
            time.sleep(0.5)  # Voorkom snelle toggles

        if not gepauzeerd:
            resultaat = bereken_pi(precisie)
            if precisie % 10 == 0:
                print(f"{precisie} decimalen: {resultaat}")
            precisie += 1

        if keyboard.is_pressed("e"):
            sla_op(bestandspad, resultaat)
            break

if __name__ == "__main__":
    main()