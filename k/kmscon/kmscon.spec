%define _unpackaged_files_terminate_build 1

Name: kmscon
Version: 10.1.3
Release: alt1
Summary: KMS/DRM based System Console
Group: Terminals

License: MIT AND LGPL-2.0-or-later
URL: http://www.freedesktop.org/wiki/Software/kmscon/
VCS: https://github.com/kmscon/kmscon.git
Source: %name-%version.tar
Patch1: %name-%version.patch

BuildRequires(pre): rpm-macros-meson
BuildRequires: meson >= 1.1
BuildRequires: pkgconfig(xkbcommon)
BuildRequires: xkeyboard-config
BuildRequires: pkgconfig(libtsm) >= 4.8.0
BuildRequires: pkgconfig(libudev) >= 172
BuildRequires: pkgconfig(libdrm)
BuildRequires: libsystemd-devel pkgconfig(libsystemd)
BuildRequires: pkgconfig(gbm)
BuildRequires: pkgconfig(egl)
BuildRequires: pkgconfig(glesv2)
BuildRequires: pkgconfig(pango) pkgconfig(pangoft2)
BuildRequires: pkgconfig(pixman-1)
BuildRequires: pkgconfig(check)
BuildRequires: pkgconfig(dbus-1)
BuildRequires: termutils-devel
BuildRequires: xsltproc docbook-style-xsl docbook-dtds

# check
BuildRequires: alt-issue
BuildRequires: fonts-ttf-dejavu

# https://bugzilla.altlinux.org/60164
Requires: fontconfig
Requires: xkeyboard-config >= 2.46-alt2
Requires: fonts-ttf-Hack

%description
Kmscon is a simple terminal emulator based on Linux kernel mode setting (KMS).
It is an attempt to replace the in-kernel VT implementation with a user-space
console. See kmscon(1) man-page for usage information.

%prep
%setup
%patch1 -p1

%build
# Patch out tests we have to skip.
sed -i /"'"output"'"/c"# 'output' needs /dev/dri/card*" tests/meson.build
sed -i /"'"vt"'"/c"# 'vt' hangs in hasher" tests/meson.build

%meson
%meson_build

%install
%meson_install
mv %buildroot/%_sysconfdir/%name/kmscon.conf.example \
	%buildroot/%_sysconfdir/%name/%name.conf

%check
%meson_test

%files
%doc COPYING NEWS.md README.md
%config(noreplace) %_sysconfdir/%name/%name.conf
%_bindir/%name
%_bindir/%name-launch-gui
%_unitdir/*.service
%dir %_libdir/%name
%_libdir/%name/mod-*.so
%_datadir/terminfo/k/kmscon
%_man1dir/%name.1.*
%_man5dir/%name.conf.5.*

%changelog
* Wed Dec 02 2026 Anton Midyukov <antohami@altlinux.org> 10.1.3-alt1
- New version 10.1.3.

* Fri Nov 20 2026 Anton Midyukov <antohami@altlinux.org> 10.1.2-alt1
- New version 10.1.2.

* Mon Nov 09 2026 Anton Midyukov <antohami@altlinux.org> 10.1.1-alt1
- New version 10.1.1.

* Wed Oct 28 2026 Anton Midyukov <antohami@altlinux.org> 10.1.0-alt1
- New version 10.1.0.

* Sun Sep 27 2026 Anton Midyukov <antohami@altlinux.org> 10.0.4-alt1
- New version 10.0.4.

* Sat Sep 05 2026 Anton Midyukov <antohami@altlinux.org> 10.0.3-alt1
- New version 10.0.3.

* Fri Aug 21 2026 Anton Midyukov <antohami@altlinux.org> 10.0.2-alt1
- New version 10.0.2.

* Thu Aug 20 2026 Anton Midyukov <antohami@altlinux.org> 10.0.1-alt2
- Add depends on fontconfig, xkeyboard-config, fonts-ttf-Hack (Closes: 60164).
- kmscon.conf: set term and font.

* Mon Aug 03 2026 Anton Midyukov <antohami@altlinux.org> 10.0.1-alt1
- New version 10.0.1.

* Tue Mar 03 2026 Alexey Shabalin <shaba@altlinux.org> 9.3.2-alt1
- updated from 9.1.0 to 9.3.2

* Fri Jul 25 2025 Alexey Shabalin <shaba@altlinux.org> 9.1.0-alt1
- New version 9.1.0.

* Fri Jun 21 2024 Alexey Shabalin <shaba@altlinux.org> 9.0.0-alt2
- backport commit from upstream "Use correct systemd system unit directory".

* Fri Mar 10 2023 Arseny Maslennikov <arseny@altlinux.org> 9.0.0-alt1
- 8.0.40.g01dd0a2 -> 9.0.0.

* Thu Aug 15 2019 Alexey Shabalin <shaba@altlinux.org> 8-alt4.40.g01dd0a2
- disable post/preun scripts

* Thu Aug 01 2019 Alexey Shabalin <shaba@altlinux.org> 8-alt3.40.g01dd0a2
- Update to git snapshot 01dd0a2

* Tue Jan 23 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 8-alt2
- Fixed build with new systemd and glibc.

* Tue Jun 17 2014 Alexey Shabalin <shaba@altlinux.ru> 8-alt1
- initial build
