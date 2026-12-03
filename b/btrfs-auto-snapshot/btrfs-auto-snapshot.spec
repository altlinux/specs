Name: btrfs-auto-snapshot
Version: 2.1.2
Release: alt1

Summary: Automatic periodic snapshots for Btrfs filesystems

License: GPL-2.0-or-later
Group: System/Configuration/Other
Url: https://github.com/hunleyd/btrfs-auto-snapshot
# Source-url: https://github.com/hunleyd/btrfs-auto-snapshot/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar

BuildArch: noarch

%description
A Bash utility to create, rotate and destroy periodic Btrfs snapshots.
It can operate on selected subvolumes or all mounted Btrfs filesystems,
with labels and retention policies suitable for scheduling with cron.
Snapshots are read-only by default and stored in a .btrfs directory.

%prep
%setup

%install
install -Dm755 %name %buildroot%_bindir/%name

%check
bash -n %name
bash %name --help | grep -F 'v%version'

%files
%doc README.md LICENSE
%_bindir/%name

%changelog
* Thu Dec 03 2026 Vitaly Lipatov <lav@altlinux.ru> 2.1.2-alt1
- new version 2.1.2

* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 2.1.1-alt1
- initial build for Sisyphus (closes: #60652)

