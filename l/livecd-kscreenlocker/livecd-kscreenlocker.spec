Name: livecd-kscreenlocker
Version: 0.1.0
Release: alt1

Group: System/Configuration/Other
Summary: Disable automatic screen locking in LiveCD
License: GPL-2.0-or-later

BuildArch: noarch

Requires: qmergeinifiles

Source: %name-%version.tar

%description
Service to disable automatic screen locking and locking on resume in LiveCD.

%prep
%setup

%install
install -pDm0755 livecd-kscreenlocker-defaults %buildroot/%_bindir/livecd-kscreenlocker-defaults
install -pDm0644 livecd-kscreenlocker.service %buildroot%_unitdir/livecd-kscreenlocker.service
mkdir -p %buildroot/%_unitdir/multi-user.target.wants/
ln -sr %buildroot/%_unitdir/livecd-kscreenlocker.service %buildroot/%_unitdir/multi-user.target.wants/

%files
%_bindir/livecd-kscreenlocker-defaults
%_unitdir/livecd-kscreenlocker.service
%_unitdir/multi-user.target.wants/livecd-kscreenlocker.service

%changelog
* Tue Dec 29 2026 Sergey V Turchin <zerg@altlinux.org> 0.1.0-alt1
- initial build
