
# import matplotlib.pyplot as plt
# import json

# def render_diagram(diagram_json: str, save_path="diagram.png"):
#     # -----------------------------
#     # Clean markdown JSON fences
#     # -----------------------------
#     clean = diagram_json.strip()

#     if clean.startswith("```"):
#         clean = clean.replace("```json", "")
#         clean = clean.replace("```", "")
#         clean = clean.strip()

#     # Parse JSON safely
#     spec = json.loads(clean)

#     fig, ax = plt.subplots()

#     # -----------------------------
#     # Draw blocks
#     # -----------------------------
#     for block in spec.get("blocks", []):
#         x, y = block["x"], block["y"]
#         name = block["name"]
#         ax.add_patch(plt.Rectangle((x, y), 1, 0.5))
#         ax.text(x + 0.1, y + 0.6, name)

#     # -----------------------------
#     # Draw springs
#     # -----------------------------
#     for spring in spec.get("springs", []):
#         # Simple horizontal spring assumption
#         bx = next(b for b in spec["blocks"] if b["name"] == spring["from"])
#         by = next(b for b in spec["blocks"] if b["name"] == spring["to"])

#         x1 = bx["x"] + 1
#         x2 = by["x"]
#         y = bx["y"] + 0.25

#         ax.plot([x1, x2], [y, y], linestyle="--")
#         ax.text((x1 + x2) / 2, y + 0.15, "Spring (k)")

#     # -----------------------------
#     # Draw arrows
#     # -----------------------------
#     for arrow in spec.get("arrows", []):
#         if arrow["type"] == "velocity":
#             block = next(b for b in spec["blocks"] if b["name"] == arrow["on"])
#             x = block["x"] - 0.5
#             y = block["y"] + 0.25

#             if arrow["direction"] == "right":
#                 ax.arrow(x, y, 0.4, 0, head_width=0.05, length_includes_head=True)
#                 ax.text(x, y + 0.15, "v →")

#     # -----------------------------
#     # Final plot settings
#     # -----------------------------
#     ax.set_xlim(0, 8)
#     ax.set_ylim(0, 4)
#     ax.set_aspect("equal")
#     ax.axis("off")

#     plt.savefig(save_path, dpi=200, bbox_inches="tight")
#     plt.show()

#     print(f"Diagram saved to: {save_path}")


import matplotlib.pyplot as plt
import json
import numpy as np

def draw_zigzag_spring(ax, x1, x2, y, turns=8, amplitude=0.1):
    xs = np.linspace(x1, x2, turns * 2 + 1)
    ys = []
    for i in range(len(xs)):
        if i == 0 or i == len(xs) - 1:
            ys.append(y)
        else:
            ys.append(y + amplitude * (-1 if i % 2 == 0 else 1))
    ax.plot(xs, ys, linewidth=2)

def render_diagram(diagram_json: str, save_path="diagram.png"):
    # -----------------------------
    # Clean markdown JSON fences
    # -----------------------------
    clean = diagram_json.strip()
    if clean.startswith("```"):
        clean = clean.replace("```json", "").replace("```", "").strip()

    spec = json.loads(clean)

    fig, ax = plt.subplots(figsize=(8, 4))

    blocks = spec.get("blocks", [])

    # -----------------------------
    # Auto-shift to avoid negative x
    # -----------------------------
    min_x = min(b["x"] for b in blocks)
    shift = -min_x + 1 if min_x < 0 else 0

    for b in blocks:
        b["x"] += shift

    # -----------------------------
    # Draw ground
    # -----------------------------
    ax.plot([0, 10], [-0.1, -0.1], color="black", linewidth=2)
    ax.text(4, -0.4, "Frictionless Surface", ha="center")

    # -----------------------------
    # Draw blocks
    # -----------------------------
    for block in blocks:
        x, y = block["x"], block["y"]
        name = block["name"]
        ax.add_patch(plt.Rectangle((x, y), 1, 0.6, color="#4C8EDA"))
        ax.text(x + 0.5, y + 0.75, name, ha="center", fontsize=10, weight="bold")

    # -----------------------------
    # Draw spring (zig-zag)
    # -----------------------------
    for spring in spec.get("springs", []):
        bx = next(b for b in blocks if b["name"] == spring["from"])
        by = next(b for b in blocks if b["name"] == spring["to"])

        x1 = bx["x"] + 1
        x2 = by["x"]
        y = bx["y"] + 0.3

        draw_zigzag_spring(ax, x1, x2, y)
        ax.text((x1 + x2) / 2, y + 0.25, "Spring (k)", ha="center")

    # -----------------------------
    # Draw velocity arrows
    # -----------------------------
    for arrow in spec.get("arrows", []):
        if arrow["type"] == "velocity":
            block = next(b for b in blocks if b["name"] == arrow["on"])
            x = block["x"] - 0.6
            y = block["y"] + 0.3

            if arrow["direction"] == "right":
                ax.arrow(x, y, 0.5, 0, head_width=0.08, head_length=0.12, fc="black", ec="black")
                ax.text(x, y + 0.25, "v", fontsize=10)

    # -----------------------------
    # Axis formatting
    # -----------------------------
    ax.set_xlim(0, 10)
    ax.set_ylim(-1, 3)
    ax.set_aspect("equal")
    ax.axis("off")

    plt.savefig(save_path, dpi=200, bbox_inches="tight")
    plt.show()

    print(f"Diagram saved to: {save_path}")
