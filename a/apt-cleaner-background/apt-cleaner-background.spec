
Name: apt-cleaner-background
Version: 0.1.0
Release: alt1

Requires: apt

Group: System/Configuration/Packaging
Summary: Monthly background cleanup of the APT package cache
License: MIT
URL: https://git.altlinux.org/gears/a/apt-cleaner-background.git
VCS: https://git.altlinux.org/gears/a/apt-cleaner-background.git

BuildArch: noarch

Source0: %name-%version.tar

%description
apt-cleaner-background runs `apt-get clean` from a monthly systemd timer.
The timer is enabled on initial installation. Missed runs are performed
when the timer becomes active again.

%prep
%setup

%install
install -D -m 0644 apt-cleaner-background.service %buildroot/%_unitdir/apt-cleaner-background.service
install -D -m 0644 apt-cleaner-background.timer %buildroot/%_unitdir/apt-cleaner-background.timer
mkdir -p %buildroot/%_unitdir/timers.target.wants/
ln -sr %buildroot/%_unitdir/apt-cleaner-background.timer %buildroot/%_unitdir/timers.target.wants/

%files
%doc LICENSE
%_unitdir/apt-cleaner-background.service
%_unitdir/apt-cleaner-background.timer
%_unitdir/timers.target.wants/apt-cleaner-background.timer

%changelog
* Mon Dec 28 2026 Sergey V Turchin <zerg@altlinux.org> 0.1.0-alt1
- initial build
