import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

def draw_physics_diagram():
    fig, ax = plt.subplots(figsize=(10, 4))
    
    # Ground
    ax.axhline(0, color='black', linewidth=2)
    # Ground hatch/pattern (ticks)
    x_ticks = np.linspace(0, 10, 50)
    for x in x_ticks:
        ax.plot([x, x-0.1], [0, -0.2], color='black', linewidth=1)

    # Block X
    bx_x, bx_y = 1, 0
    bx_w, bx_h = 1.5, 1.5
    block_x = patches.Rectangle((bx_x, bx_y), bx_w, bx_h, linewidth=2, edgecolor='black', facecolor='lightgray')
    ax.add_patch(block_x)
    ax.text(bx_x + bx_w/2, bx_y + bx_h/2, '$m_x$', fontsize=14, ha='center', va='center', fontweight='bold')
    
    # Velocity arrow for Block X
    ax.annotate('', xy=(bx_x + bx_w + 1, bx_y + bx_h/2), xytext=(bx_x + bx_w, bx_y + bx_h/2),
                arrowprops=dict(arrowstyle='->', lw=2, color='blue'))
    ax.text(bx_x + bx_w + 0.5, bx_y + bx_h/2 + 0.2, '$v_x$', fontsize=12, ha='center', color='blue')

    # Block Y
    by_x, by_y = 6, 0
    by_w, by_h = 1.5, 1.5
    block_y = patches.Rectangle((by_x, by_y), by_w, by_h, linewidth=2, edgecolor='black', facecolor='lightgray')
    ax.add_patch(block_y)
    ax.text(by_x + by_w/2, by_y + by_h/2, '$m_y$', fontsize=14, ha='center', va='center', fontweight='bold')

    # Spring attached to Block Y
    spring_start_x = by_x - 2
    spring_end_x = by_x
    spring_y = by_y + by_h/2
    
    # Generate zigzag for spring
    num_coils = 10
    spring_x = np.linspace(spring_start_x, spring_end_x, 100)
    spring_zigzag = 0.3 * np.sin(2 * np.pi * num_coils * (spring_x - spring_start_x) / (spring_end_x - spring_start_x))
    ax.plot(spring_x, spring_y + spring_zigzag, color='black', linewidth=1.5)
    
    # Label for spring constant k
    ax.text((spring_start_x + spring_end_x)/2, spring_y + 0.5, '$k$', fontsize=12, ha='center')

    # Set limits and hide axes
    ax.set_xlim(0, 10)
    ax.set_ylim(-1, 3)
    ax.set_aspect('equal')
    ax.axis('off')
    
    plt.title("Modified Physics Problem: Block X moving towards Block Y with Spring", fontsize=16)
    plt.tight_layout()
    plt.savefig('diagram_modified_reference.png', dpi=300)

if __name__ == "__main__":
    draw_physics_diagram()
