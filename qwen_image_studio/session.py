from dataclasses import dataclass, field
from typing import Dict, List

MAX_REFERENCE_IMAGES = 10
MAX_CONSISTENT_TURNS = 100

ASPECT_PRESETS: Dict[str, tuple[int, int]] = {
    "16:9": (2048, 1152),
    "1:1": (1536, 1536),
    "9:16": (1152, 2048),
    "4:3": (1792, 1344),
}

@dataclass
class EditTurn:
    turn_index: int
    prompt: str
    seed: int
    consistent_edit: bool = True
    native_rgba: bool = False
    guidance_scale: float = 4.5
    steps: int = 28

@dataclass
class StudioSession:
    model_id: str = "qwen-image-3.5"
    aspect: str = "16:9"
    references: List[str] = field(default_factory=list)
    turns: List[EditTurn] = field(default_factory=list)

    def add_reference(self, path: str) -> None:
        if len(self.references) >= MAX_REFERENCE_IMAGES:
            raise ValueError(f"reference limit exceeded ({MAX_REFERENCE_IMAGES})")
        self.references.append(path)

    def add_turn(self, prompt: str, seed: int, native_rgba: bool = False) -> EditTurn:
        if len(self.turns) >= MAX_CONSISTENT_TURNS:
            raise ValueError(f"turn limit exceeded ({MAX_CONSISTENT_TURNS})")
        turn = EditTurn(
            turn_index=len(self.turns) + 1,
            prompt=prompt.strip(),
            seed=seed,
            consistent_edit=True,
            native_rgba=native_rgba,
        )
        self.turns.append(turn)
        return turn

def build_request_envelope(session: StudioSession) -> Dict[str, object]:
    if session.aspect not in ASPECT_PRESETS:
        raise ValueError(f"unsupported aspect preset: {session.aspect}")
    w, h = ASPECT_PRESETS[session.aspect]
    latest = session.turns[-1] if session.turns else None
    return {
        "model": session.model_id,
        "resolution": {"width": w, "height": h, "aspect": session.aspect},
        "reference_count": len(session.references),
        "references": session.references,
        "turn_count": len(session.turns),
        "active_turn": None if latest is None else {
            "index": latest.turn_index,
            "prompt": latest.prompt,
            "seed": latest.seed,
            "consistent_edit": latest.consistent_edit,
            "output_format": "png_rgba" if latest.native_rgba else "png_rgb",
            "guidance_scale": latest.guidance_scale,
            "steps": latest.steps,
        },
    }
