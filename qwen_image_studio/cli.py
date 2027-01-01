import argparse
import json
from .session import StudioSession, build_request_envelope

def main() -> int:
    parser = argparse.ArgumentParser(prog="qwen-image-cli")
    parser.add_argument("--aspect", default="16:9", choices=["16:9", "1:1", "9:16", "4:3"])
    parser.add_argument("--prompt", default="Editorial neon typography poster with crisp lighting")
    parser.add_argument("--seed", type=int, default=409281)
    parser.add_argument("--rgba", action="store_true")
    parser.add_argument("--ref", action="append", default=[])
    args = parser.parse_args()

    session = StudioSession(aspect=args.aspect)
    for r in args.ref:
        session.add_reference(r)
    session.add_turn(args.prompt, seed=args.seed, native_rgba=args.rgba)
    print(json.dumps(build_request_envelope(session), indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
