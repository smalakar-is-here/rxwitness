"""Client for CCDriver. Usage: python cc.py "cmd1" "cmd2" ...  (each arg = one driver command)."""
import socket
import sys


def send(cmds, port=47123, timeout=600):
    s = socket.create_connection(("127.0.0.1", port), timeout=timeout)
    f = s.makefile("rw", encoding="utf-8", newline="\n")
    out = []
    for c in cmds:
        f.write(c + "\n")
        f.flush()
        lines = []
        while True:
            ln = f.readline()
            if not ln or ln.rstrip("\r\n") == "<<END>>":
                break
            lines.append(ln.rstrip("\r\n"))
        out.append("\n".join(lines))
    s.close()
    return out


if __name__ == "__main__":
    for c, r in zip(sys.argv[1:], send(sys.argv[1:])):
        print(f">>> {c}\n{r}")
