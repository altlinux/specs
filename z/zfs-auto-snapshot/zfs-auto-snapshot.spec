Name: zfs-auto-snapshot
Version: 1.2.4
Release: alt1

Summary: Automatic periodic snapshots for ZFS

License: GPL-2.0-or-later
Group: System/Configuration/Other
URL: https://github.com/zfsonlinux/zfs-auto-snapshot
# Source-url: https://github.com/zfsonlinux/zfs-auto-snapshot/archive/refs/tags/upstream/%version.tar.gz
Source: %name-%version.tar
Patch: %name-%version-alt-shell-dependencies.patch

BuildArch: noarch
BuildRequires: zfs-utils

%description
Automatically create, rotate, and destroy periodic ZFS snapshots.
The supplied cron jobs maintain frequent, hourly, daily, weekly, and
monthly snapshots. Individual datasets can opt out using the
com.sun:auto-snapshot property.

%prep
%setup
%patch -p1

%install
%makeinstall_std PREFIX=%_prefix

%check
sh -n src/zfs-auto-snapshot.sh
sh src/zfs-auto-snapshot.sh --help

%files
%doc README COPYING
%_sbindir/%name
%_man8dir/%name.8*
%config(noreplace) %_sysconfdir/cron.d/%name
%config(noreplace) %_sysconfdir/cron.hourly/%name
%config(noreplace) %_sysconfdir/cron.daily/%name
%config(noreplace) %_sysconfdir/cron.weekly/%name
%config(noreplace) %_sysconfdir/cron.monthly/%name

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 1.2.4-alt1
- initial build for Sisyphus (closes: #52133)

