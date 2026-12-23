Name: xfce4-sensors-plugin
Version: 1.5.1
Release: alt1

Summary: Sensors plugin for Xfce Desktop
License: GPLv2+
Group: Graphical desktop/XFce
Url: https://docs.xfce.org/panel-plugins/xfce4-sensors-plugin
Packager: Xfce Team <xfce@packages.altlinux.org>

Vcs: https://gitlab.xfce.org/panel-plugins/xfce4-sensors-plugin.git
Source: %name-%version.tar
Patch: %name-%version-%release.patch

%ifarch %ix86 x86_64
%def_enable xnvctrl
%else
%def_disable xnvctrl
%endif

BuildRequires(pre): meson rpm-macros-meson >= 1.3.1-alt1
BuildRequires: rpm-build-xfce4 xfce4-dev-tools
BuildRequires: gcc-c++
BuildRequires: libxfce4panel-gtk3-devel >= 4.18.0 libxfce4ui-gtk3-devel >= 4.18.0 libxfce4util-devel >= 4.18.0
BuildRequires: hddtemp libsensors3-devel libnotify-devel
%{?_enable_xnvctrl:BuildRequires: nvidia-settings-devel}

Requires: xfce4-panel hddtemp lm_sensors3

%define _unpackaged_files_terminate_build 1

%description
The sensors plugin allows to conveniently track the status of any sensor
available in your system, including mainboard and processor sensors,
harddisk sensors and ACPI. Visualization is available in three different
ways. The package also delivers a stand-alone application.

%prep
%setup
%patch -p1

%build
%meson \
	-Dhddtemp=enabled \
	-Dhddtemp-path=/usr/sbin/hddtemp \
	-Dnetcat=disabled \
	-Dlibsensors=enabled \
	-Dprocacpi=enabled \
	-Dsysfsacpi=enabled \
	%{subst_enable_meson_feature xnvctrl xnvctrl} \
	-Dlibnotify=enabled

%meson_build -v

%install
%meson_install
%find_lang %name

%files -f %name.lang
%doc NEWS AUTHORS
%_bindir/*
%_desktopdir/*.desktop
%_iconsdir/*/*/*/*
%_libdir/xfce4/panel/plugins/*.so
%_datadir/xfce4/panel/plugins/*.desktop
%_datadir/xfce4/panel/plugins/%name.css
%_man1dir/xfce4-sensors.1*

%changelog
* Wed Dec 23 2026 Mikhail Efremov <sem@altlinux.org> 1.5.1-alt1
- Updated description.
- Updated to 1.5.1.

* Wed May 21 2025 Mikhail Efremov <sem@altlinux.org> 1.5.0-alt1
- Switched to meson build.
- Updated to 1.5.0.

* Thu Dec 26 2024 Mikhail Efremov <sem@altlinux.org> 1.4.5-alt1
- Dropped obsoleted patch.
- Updated to 1.4.5.

* Thu Nov 03 2022 Mikhail Efremov <sem@altlinux.org> 1.4.4-alt1
- Updated BR.
- Dropped obsoleted patch.
- Updated to 1.4.4.

* Wed Nov 02 2022 Mikhail Efremov <sem@altlinux.org> 1.4.3-alt2.gda5c5f1
- Upstream git snapshot (fixes build).

* Wed Feb 02 2022 Mikhail Efremov <sem@altlinux.org> 1.4.3-alt1
- Updated to 1.4.3.

* Mon Jan 31 2022 Mikhail Efremov <sem@altlinux.org> 1.4.2-alt2
- Fixed translations.

* Wed Jan 12 2022 Mikhail Efremov <sem@altlinux.org> 1.4.2-alt1
- Don't use -export-symbols-regex for libxfce4sensors.
- Dropped obsoleted patch.
- Updated to 1.4.2.

* Fri Aug 13 2021 Mikhail Efremov <sem@altlinux.org> 1.4.1-alt2
- Increase tachometers spacing (closes: #40699).

* Tue Jul 27 2021 Mikhail Efremov <sem@altlinux.org> 1.4.1-alt1
- Enabled xnvctrl support.
- Updated to 1.4.1.

* Mon Dec 28 2020 Mikhail Efremov <sem@altlinux.org> 1.3.95-alt1
- Updated to 1.3.95.

* Mon Sep 14 2020 Mikhail Efremov <sem@altlinux.org> 1.3.92-alt2.g2aff2bd
- Disabled xnvctrl support.
- Added Vcs tag.
- Updated Url tag.
- Don't use rpm-build-licenses.
- Upstream git snapshot.

* Wed Jan 16 2019 Mikhail Efremov <sem@altlinux.org> 1.3.92-alt1
- Updated to 1.3.92.

* Mon Oct 29 2018 Mikhail Efremov <sem@altlinux.org> 1.3.90-alt2
- Enable xnvctrl on x86_64 too.

* Thu Oct 25 2018 Mikhail Efremov <sem@altlinux.org> 1.3.90-alt1
- Enabled xnvctrl support on x86.
- Updated to 1.3.90.

* Wed Aug 22 2018 Mikhail Efremov <sem@altlinux.org> 1.3.0-alt1
- Update url.
- Enable debug (minimum level).
- Use _unpackaged_files_terminate_build.
- Updated to 1.3.0.

* Fri Feb 27 2015 Mikhail Efremov <sem@altlinux.org> 1.2.6-alt1
- Fix Xfce name (XFce,XFCE -> Xfce).
- Updated to 1.2.6.

* Thu May 31 2012 Mikhail Efremov <sem@altlinux.org> 1.2.5-alt1
- Updated to 1.2.5.

* Mon Apr 16 2012 Mikhail Efremov <sem@altlinux.org> 1.2.3-alt3
- Rebuild against libxfce4util.so.6 (libxfce4util-4.9).

* Wed Jan 11 2012 Mikhail Efremov <sem@altlinux.org> 1.2.3-alt2
- Rebuild with xfce4-panel-4.9.

* Fri Oct 14 2011 Mikhail Efremov <sem@altlinux.org> 1.2.3-alt1
- Drop obsoleted patches.
- Updated to 1.2.3.

* Tue Feb 08 2011 Mikhail Efremov <sem@altlinux.org> 1.0.0-alt1
- Drop xfce4-sensors-plugin-asneeded.patch.
- Port to xfce4-panel 4.7.
- Add xfce4-sensors-plugin-1.0.0-fedora-dso.patch.
- Spec updated, tar.bz2 -> tar.
- Drop watch file.
- Updated to 1.0.0.

* Mon Dec 29 2008 Eugene Ostapets <eostapets@altlinux.ru> 0.10.99.6-alt1
- new version

* Sat Jan 05 2008 Eugene Ostapets <eostapets@altlinux.ru> 0.10.99.3-alt1
- new version
- add watch file

* Mon Dec 18 2006 Eugene Ostapets <eostapets@altlinux.ru> 0.10.0-alt1
- new version

* Sun Sep 18 2005 Eugene Ostapets <eostapets@altlinux.ru> 0.7.0-alt1
-  new version

* Thu Aug 18 2005 Eugene Ostapets <eostapets@altlinux.ru> 0.6.1-alt1
- First build for Sisyphus.

