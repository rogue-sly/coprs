# Building RPMs for COPR with Mock

## Prerequisites

```bash
sudo dnf install -y mock spectool rpm-build
```

## Workflow

> [!NOTE]
> You can alternatively use mise tasks instead
> which are a lot more easier to work around with

All commands assume the repo root as working directory.

### 1. Download sources

```bash
cd projects/
spectool -g -R project.spec
```

Downloads all `Source0..N` tarballs to the current directory.

### 2. Build an SRPM

```bash
rpmbuild -bs project.spec
```

Produces `~/rpmbuild/SRPMS/project-<version>-<release>.fc44.src.rpm`.

### 3. Rebuild in a clean mock chroot

```bash
sudo mock -r fedora-43-x86_64 --rebuild ~/rpmbuild/SRPMS/project-*.src.rpm
```

This simulates the exact COPR build environment. Resulting RPMs land at `/var/lib/mock/fedora-43-x86_64/result/`.

## Useful mock commands

| Command                                     | What it does                       |
| ------------------------------------------- | ---------------------------------- |
| `mock -r <chroot> --rebuild <src.rpm>`      | Full SRPM rebuild                  |
| `mock -r <chroot> --init`                   | Create chroot (install base)       |
| `mock -r <chroot> --install <pkg>`          | Install extra packages into chroot |
| `mock -r <chroot> --shell`                  | Open a shell inside the chroot     |
| `mock -r <chroot> --clean`                  | Delete the chroot                  |
| `mock -r <chroot> --no-clean --rebuild ...` | Reuse existing chroot (faster)     |

## Available chroots

```bash
ls /etc/mock/ | grep fedora
```

Common ones: `fedora-43-x86_64.cfg`, `fedora-43-aarch64.cfg`, `fedora-rawhide-x86_64.cfg`.

## Installing the result to test

```bash
sudo dnf install /var/lib/mock/fedora-43-x86_64/result/*.rpm
```

## Full Cycle

```bash
cd projects
spectool -g -R project.spec
rpmbuild -bs project.spec
sudo mock -r fedora-43-x86_64 --rebuild ~/rpmbuild/SRPMS/project-*.src.rpm
```
