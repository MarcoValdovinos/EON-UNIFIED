# EON 0.5 - CLI. NO duplica lógica. Usa motores existentes.
# claim -> eon.epistemic.claims, verify -> eon.verifier.independent via subprocess, checkpoint -> NUNCA silencioso, requiere --confirm.
import argparse, sys, subprocess
def cmd_claim(args):
    if args.list:
        from eon.epistemic.claims import load_claims
        claims = load_claims()
        print(f"Claims: {len(claims)}")
        for c in claims:
            print(f"  {c['claim_id']} - {c['statement']} - {c['epistemic_state']}")
        return 0
    if args.add:
        print("FAIL claim --add todavía no conectado en 0.5 esqueleto, Usa --list. No modificamos ledger sin pruebas.")
        return 2
    print("Usa: python3 -m eon claim --list")
    return 2
def cmd_verify(args):
    r = subprocess.run([sys.executable, "-m", "eon.verifier.independent"])
    return r.returncode
def cmd_checkpoint(args):
    if not args.confirm:
        print("DRY-RUN checkpoint, No se creó nada.")
        print("Para crear de verdad: python3 -m eon checkpoint --confirm")
        print("Regla 0.5: ningún checkpoint silencioso.")
        return 0
    print("Checkpoint --confirm recibido, En 0.5 esqueleto todavía no crea, solo valida que el flag llegó.")
    print("Checkpoint 5 se creará solo cuando el esquema esté probado, Por ahora: DRY-RUN + confirm = OK.")
    return 0
def main(argv=None):
    p = argparse.ArgumentParser(prog="eon", description="EON - Conserva contradicciones sin borrar rastro. TEST_ONLY.")
    sub = p.add_subparsers(dest="cmd", required=True)
    pc = sub.add_parser("claim", help="Listar claims. No modifica ledger en esqueleto 0.5.")
    pc.add_argument("--list", action="store_true")
    pc.add_argument("--add", action="store_true")
    pc.set_defaults(func=cmd_claim)
    pv = sub.add_parser("verify", help="Verifica con verificador independiente")
    pv.set_defaults(func=cmd_verify)
    pk = sub.add_parser("checkpoint", help="DRY-RUN. --confirm reservado, todavia no crea checkpoint en esqueleto 0.5.")
    pk.add_argument("--confirm", action="store_true")
    pk.set_defaults(func=cmd_checkpoint)
    args = p.parse_args(argv)
    return args.func(args)
if __name__ == "__main__":
    sys.exit(main())
