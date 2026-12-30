# Bully leader election

The five-process simulator passes ELECTION, OK, and COORDINATOR messages over local socket pairs and records each message. A process waits for higher-ID responses; the highest live process becomes coordinator. Injecting P5's crash causes P4 to initiate a new election.

Run `python bully.py`; install pytest with `python -m pip install -r requirements.txt` and run `python -m pytest -q`.
