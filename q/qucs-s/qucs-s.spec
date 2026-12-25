# Unpackaged files in buildroot should terminate build
%define _unpackaged_files_terminate_build 1

Name: qucs-s
Version: 26.2.0
Release: alt1

Summary: Circuit simulator
License: GPL-2.0-or-later
Group: Education
URL: https://github.com/ra3xdh/qucs_s
VCS: https://github.com/ra3xdh/qucs_s

Source: %name-%version.tar
Patch: %name-%version-%release.patch

AutoProv: nopython3

Buildrequires(pre): rpm-macros-cmake
BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: flex
BuildRequires: qt6-base-devel
BuildRequires: qt6-tools-devel
BuildRequires: qt6-svg-devel
BuildRequires: qt6-charts-devel
BuildRequires: rpm-build-python3
Requires: qucsator_rf >= 1.0.7
Requires: ngspice >= 45
Requires: rxcalc
Requires: qucs-sspar-viewer
# https://bugzilla.altlinux.org/47318
Requires: qt6-svg
%add_python3_path %_datadir/%name/python

Obsoletes: qucs-s-data =< %EVR
Provides: qucs-s-data = %EVR

%description
Qucs-S is spin-off of Qucs.

Qucs is an integrated circuit simulator which means you are
able to setup a circuit with a graphical user interface (GUI)
and simulate the large-signal, small-signal and noise
behaviour of the circuit. After that simulation has finished
you can view the simulation results on a presentation page or
window.

%prep
%setup
%patch -p1

%build
%cmake -DCMAKE_BUILD_TYPE=Release -DUPDATE_TRANSLATIONS=On
%cmake_build

%install
%cmake_install

for l in $(find %buildroot%_datadir/%name/lang -name \*.qm); do
    echo -n $l | sed 's,.*_\(.*\)\.qm,%%lang\(\1\) ,'
    echo $l | sed "s,%buildroot,,"
done > %name.lang

%files
%doc AUTHORS COPYING NEWS.md README.md README_qucs
%_bindir/*
%_desktopdir/*
%_datadir/%name
%_datadir/metainfo/io.github.ra3xdh.qucs_s.metainfo.xml
%_iconsdir/hicolor/*/apps/*
%_man1dir/*

%changelog
* Fri Dec 25 2026 Anton Midyukov <antohami@altlinux.org> 26.2.0-alt1
- New version 26.2.0.

* Wed Apr 29 2026 Polina Poidenko <polipoki@altlinux.org> 26.1.1-alt1
- New version 26.1.1.

* Thu Apr 16 2026 Anton Midyukov <antohami@altlinux.org> 26.1.0-alt2
- qucs-s.desktop: update categories.

* Thu Apr 16 2026 Anton Midyukov <antohami@altlinux.org> 26.1.0-alt1
- New version 26.1.0.

* Sun Sep 07 2025 Anton Midyukov <antohami@altlinux.org> 25.2.0-alt2
- Update Russian translations.

* Sun Sep 07 2025 Anton Midyukov <antohami@altlinux.org> 25.2.0-alt1
- New version 25.2.0.

* Fri Apr 11 2025 Anton Midyukov <antohami@altlinux.org> 25.1.2-alt1
- New version 25.1.2.

* Sun Mar 16 2025 Anton Midyukov <antohami@altlinux.org> 25.1.1-alt1
- New version 25.1.1.

* Thu Feb 20 2025 Anton Midyukov <antohami@altlinux.org> 25.1.0-alt1
- New version 25.1.0.

* Fri Nov 15 2024 Anton Midyukov <antohami@altlinux.org> 24.4.1-alt1
- New version 24.4.1.

* Fri Nov 01 2024 Anton Midyukov <antohami@altlinux.org> 24.4.0-alt2
- Update Russian translation

* Fri Nov 01 2024 Anton Midyukov <antohami@altlinux.org> 24.4.0-alt1
- New version 24.4.0.

* Tue Sep 24 2024 Anton Midyukov <antohami@altlinux.org> 24.3.2-alt1
- New version 24.3.2

* Tue Sep 10 2024 Anton Midyukov <antohami@altlinux.org> 24.3.1-alt1
- New version 24.3.1

* Thu Aug 08 2024 Anton Midyukov <antohami@altlinux.org> 24.3.0-alt2
- Update russian translation (thanks Olesya Gerasimenko)

* Wed Jul 24 2024 Anton Midyukov <antohami@altlinux.org> 24.3.0-alt1
- New version 24.3.0

* Sun Mar 31 2024 Anton Midyukov <antohami@altlinux.org> 24.2.1-alt1
- New version 24.2.1

* Wed Mar 27 2024 Anton Midyukov <antohami@altlinux.org> 24.2.0-alt1
- New version 24.2.0
- do not provide python3 modules

* Sat Feb 17 2024 Anton Midyukov <antohami@altlinux.org> 24.1.0-alt2
- Update Russian translation

* Fri Feb 16 2024 Anton Midyukov <antohami@altlinux.org> 24.1.0-alt1
- New version 24.1.0

* Fri Oct 27 2023 Anton Midyukov <antohami@altlinux.org> 2.1.0-alt3
- 2.1.0 release
- build with qt6

* Wed Oct 18 2023 Anton Midyukov <antohami@altlinux.org> 2.1.0-alt2.20231018
- update russian translation
- use git diff instead patches
- remove outdated patch

* Wed Oct 18 2023 Anton Midyukov <antohami@altlinux.org> 2.1.0-alt1.20231017
- new snapshot with update russian translations

* Sun Aug 20 2023 Anton Midyukov <antohami@altlinux.org> 2.0.0-alt1
- New version 2.0.0.
- Update Url.

* Thu Jun 08 2023 Anton Midyukov <antohami@altlinux.org> 1.1.0-alt1
- New version 1.1.0.

* Tue Apr 25 2023 Anton Midyukov <antohami@altlinux.org> 1.0.2-alt1
- New version 1.0.2.

* Sun Feb 05 2023 Anton Midyukov <antohami@altlinux.org> 1.0.1-alt1
- new version 1.0.1

* Mon Oct 31 2022 Anton Midyukov <antohami@altlinux.org> 1.0.0-alt1
- new version 1.0.0

* Sun Jul 03 2022 Anton Midyukov <antohami@altlinux.org> 0.0.24-alt1
- new version 0.0.24

* Fri Mar 18 2022 Anton Midyukov <antohami@altlinux.org> 0.0.23-alt2
- fix S4Q_workdir variable with first running (Closes: 42122)

* Mon Feb 21 2022 Anton Midyukov <antohami@altlinux.org> 0.0.23-alt1
- new version 0.0.23
- drop subpackage qucs-s-data
- do not require qucs (qucs needed qt4, qucsator is not default more)

* Fri May 21 2021 Anton Midyukov <antohami@altlinux.org> 0.0.22-alt1
- new version 0.0.22

* Fri Nov 02 2018 Anton Midyukov <antohami@altlinux.org> 0.0.21-alt1
- new version 0.0.21

* Fri Jul 13 2018 Anton Midyukov <antohami@altlinux.org> 0.0.20-alt2.1
- rebuilt for aarch64

* Tue Nov 14 2017 Anton Midyukov <antohami@altlinux.org> 0.0.20-alt2
- Fix path to xspice

* Thu Nov 02 2017 Anton Midyukov <antohami@altlinux.org> 0.0.20-alt1
- Initial build for ALT Sisyphus.
