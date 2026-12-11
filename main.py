import os

TAB = bytes(48 if i in (35, 10) else 49 for i in range(256))


def solve(data):
    find = data.find
    pos = find(b"\n") + 1
    total = int(data[:pos - 1])
    out = []
    for _ in range(total):
        sp = find(b" ", pos)
        nl = find(b"\n", sp)
        rows = int(data[pos:sp])
        cols = int(data[sp + 1:nl])
        start = nl + 1
        end = start + rows * (cols + 1)
        blk = data[start:end]
        pos = end
        width = cols + 1
        size = len(blk)
        open_cells = int(blk.translate(TAB), 2)
        front_a = 1 << (size - 1 - blk.find(83))
        front_b = 1 << (size - 1 - blk.find(69))
        unseen_a = open_cells & ~front_a
        unseen_b = open_cells & ~front_b
        depth_a = depth_b = 0
        answer = -1
        while front_a and front_b:
            front_a = ((front_a << 1) | (front_a >> 1) |
                       (front_a << width) | (front_a >> width)) & unseen_a
            depth_a += 1
            if front_a & front_b:
                answer = depth_a + depth_b
                break
            if front_a & ~unseen_b:
                answer = depth_a + depth_b - 1
                break
            unseen_a &= ~front_a
            front_b = ((front_b << 1) | (front_b >> 1) |
                       (front_b << width) | (front_b >> width)) & unseen_b
            depth_b += 1
            if front_b & front_a:
                answer = depth_a + depth_b
                break
            if front_b & ~unseen_a:
                answer = depth_a + depth_b - 1
                break
            unseen_b &= ~front_b
        out.append(str(answer))
    return ("\n".join(out) + "\n").encode()


def main():
    try:
        name = os.listdir("/input")[0]
    except (OSError, IndexError):
        import sys
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))
        return
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    result = solve(data)
    stem = name[:-3] if name.endswith(".in") else name
    fd = os.open("/output/" + stem + ".out",
                 os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    os.write(fd, result)
    os.close(fd)
    os._exit(0)


main()
