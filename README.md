# command-line-assistant
command-line-assistant for rockylinux 10.3

## Steps to install command-line-assistant

```bash
git clone https://github.com/hemanth22/command-line-assistant.git
sudo dnf install python3.14
sudo alternatives --install /usr/bin/python python /usr/bin/python3.14 1
sudo alternatives --set python /usr/bin/python3.14
python -m ensurepip
python -m pip install -r requirements.txt --user
sudo install -m 755 c.py /usr/local/bin/cla
```

## How to use command-line-assistant

```bash
hemanthbitra@localhost:~/transforms_python$ cla "Hello"
Loading weights: 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 226/226 [00:00<00:00, 12705.07it/s]
Hello! How can I assist you today?
```

```bash
cla -f input.txt
```

```bash
hemanthbitra@localhost:~/transforms_python$ cat input.txt
Act as a Senior Site Reliability Engineer.

Environment:
- Rocky Linux 10.3
- Podman

Give me a single line podman command for below requirement
1. Create an nginx container by pulling image from docker hub remote repository
2. Expose port 8080.
3. Configure persistent storage volume.
4. Inspect container health.
5. Run as daemon
```
