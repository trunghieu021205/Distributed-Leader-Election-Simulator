import json
import socket


class BullySimulator:
    def __init__(self, process_ids=(1, 2, 3, 4, 5)):
        self.process_ids = tuple(sorted(process_ids))
        self.alive = set(self.process_ids)
        self.coordinator = None
        self.trace = []

    def _send(self, sender, receiver, message_type):
        sender_socket, receiver_socket = socket.socketpair()
        try:
            payload = json.dumps({
                "sender": sender,
                "receiver": receiver,
                "type": message_type,
            }).encode("utf-8")
            sender_socket.sendall(payload)
            received = json.loads(receiver_socket.recv(4096).decode("utf-8"))
            self.trace.append(
                f"P{received['sender']} -> P{received['receiver']}: {received['type']}"
            )
        finally:
            sender_socket.close()
            receiver_socket.close()

    def elect(self, starter):
        if starter not in self.alive:
            raise ValueError(f"P{starter} is not alive")
        self._send(starter, starter, "ELECTION")
        higher = [pid for pid in self.process_ids if pid > starter and pid in self.alive]
        for pid in higher:
            self._send(pid, starter, "OK")
        winner = max(self.alive)
        self._send(winner, winner, "COORDINATOR")
        for pid in sorted(self.alive - {winner}):
            self._send(winner, pid, "COORDINATOR")
        self.coordinator = winner
        return winner

    def crash(self, process_id):
        if process_id not in self.alive:
            raise ValueError(f"P{process_id} is already down")
        self.alive.remove(process_id)
        if self.coordinator == process_id:
            self.coordinator = None
            starter = max(self.alive)
            self.elect(starter)
        return self.coordinator


if __name__ == "__main__":
    simulator = BullySimulator()
    print("Initial election winner:", simulator.elect(1))
    print("P5 crash, new coordinator:", simulator.crash(5))
    print("\n".join(simulator.trace))
