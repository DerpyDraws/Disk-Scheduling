import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Input
requests = [16, 24, 43, 50, 82, 100, 140, 150, 170, 190]
head = 50

# -------- SSTF --------
def sstf(req, head):
    req = req.copy()
    visited = [False]*len(req)
    seq = [head]
    seek_times = [0]

    total_seek = 0

    for _ in range(len(req)):
        dist = [abs(head - r) if not visited[i] else float('inf') for i, r in enumerate(req)]
        idx = dist.index(min(dist))

        visited[idx] = True
        next_head = req[idx]

        move = abs(head - next_head)
        total_seek += move

        head = next_head
        seq.append(head)
        seek_times.append(total_seek)

    return seq, seek_times, total_seek


# -------- LOOK --------
def look(req, head):
    req = sorted(req)
    right = [r for r in req if r >= head]
    left = [r for r in req if r < head]

    seq = [head] + right + left[::-1]

    seek_times = [0]
    total = 0

    for i in range(1, len(seq)):
        move = abs(seq[i] - seq[i-1])
        total += move
        seek_times.append(total)

    return seq, seek_times, total


# -------- C-LOOK --------
def clook(req, head):
    req = sorted(req)
    right = [r for r in req if r >= head]
    left = [r for r in req if r < head]

    seq = [head] + right + left

    seek_times = [0]
    total = 0

    for i in range(1, len(seq)):
        move = abs(seq[i] - seq[i-1])
        total += move
        seek_times.append(total)

    return seq, seek_times, total


# Sequences
sstf_seq, sstf_seek, sstf_total = sstf(requests, head)
look_seq, look_seek, look_total = look(requests, head)
clook_seq, clook_seek, clook_total = clook(requests, head)

titles = ["SSTF", "LOOK", "C-LOOK"]
sequences = [sstf_seq, look_seq, clook_seq]
seek_lists = [sstf_seek, look_seek, clook_seek]
totals = [sstf_total, look_total, clook_total]

# Find best algorithm
min_seek = min(totals)

# -------- Animation --------
fig, axes = plt.subplots(3, 1, figsize=(12, 8))


def draw_base(ax):
    ax.hlines(0, 0, 199)

    for r in requests:
        ax.plot(r, 0, 'ko')
        ax.text(r, 0.2, str(r), ha='center', fontsize=8)

    ax.plot(0, 0, 'ko')
    ax.text(0, 0.2, '0', ha='center', fontsize=8)

    ax.plot(199, 0, 'ko')
    ax.text(199, 0.2, '199', ha='center', fontsize=8)

    ax.set_xlim(0, 199)
    ax.set_ylim(-15, 1)
    ax.set_xticks([])
    ax.set_yticks([])


def update(frame):
    for i, ax in enumerate(axes):
        ax.clear()
        draw_base(ax)

        # Highlight best algorithm
        if totals[i] == min_seek:
            ax.set_title(titles[i] + " (BEST)", color='green')
        else:
            ax.set_title(titles[i])

        seq = sequences[i]
        seek = seek_lists[i]

        x_vals = seq[:frame+1]
        y_vals = [-j for j in range(len(x_vals))]

        ax.plot(x_vals, y_vals, marker='o')

        # current head
        if frame < len(seq):
            ax.plot(x_vals[-1], y_vals[-1], 'ro')

        # show seek time at each point
        for j in range(len(x_vals)):
            ax.text(x_vals[j], y_vals[j]-0.8,
                    f"{seek[j]}",
                    ha='center', fontsize=8, color='blue')

        # show total seek time
        ax.text(5, -13,
                f"Total Seek Time = {totals[i]}",
                fontsize=10,
                color='red')


ani = animation.FuncAnimation(
    fig,
    update,
    frames=max(len(s) for s in sequences),
    interval=800,
    repeat=False
)

plt.tight_layout()
plt.show()