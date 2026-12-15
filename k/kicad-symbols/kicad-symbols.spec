# Unpackaged files in buildroot should terminate build
%define _unpackaged_files_terminate_build 1

Name: kicad-symbols
Summary: schematic symbol libraries for kicad (creation of electronic schematic diagrams)
Summary(ru_RU.UTF-8): Библиотеки электрических обозначений для kicad (разработка печатных плат)
Version: 10.0.9
Release: alt1
License: GPL-2.0-or-later
Group: Engineering
URL: https://gitlab.com/kicad/libraries/kicad-symbols
VCS: https://gitlab.com/kicad/libraries/kicad-symbols
# Source-url: https://gitlab.com/kicad/libraries/kicad-symbols/-/archive/%version/kicad-symbols-%version.tar.gz
Source: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: cmake gcc-c++
BuildRequires: %_bindir/python3

Requires: kicad-common >= %version

%description
Kicad is an open source (GPL) software for the creation of electronic
schematic diagrams and printed circuit board artwork.

%name is a set of schematic symbols library needed by kicad.

%description -l ru_RU.UTF-8
Kicad - это программное обеспечение с открытым исходным кодом для
проектирования электронных схем и получения на их основе печатных плат.

%name содержит в себе библиотеки с обозначения электронных компонентов
для kicad.

%prep
%setup

%build
%cmake
%cmake_build

%install
%cmake_install

%files
%_datadir/kicad/symbols/
%_datadir/kicad/template/sym-lib-table

%changelog
* Tue Dec 15 2026 Anton Midyukov <antohami@altlinux.org> 10.0.9-alt1
- New version 10.0.9.

* Wed Nov 04 2026 Anton Midyukov <antohami@altlinux.org> 10.0.8-alt1
- New version 10.0.8.

* Sun Oct 18 2026 Anton Midyukov <antohami@altlinux.org> 10.0.7-alt1
- New version 10.0.7.

* Sat Aug 29 2026 Anton Midyukov <antohami@altlinux.org> 10.0.6-alt1
- New version 10.0.6.

* Fri Jul 24 2026 Anton Midyukov <antohami@altlinux.org> 10.0.5-alt1
- New version 10.0.5.

* Sat Jun 20 2026 Anton Midyukov <antohami@altlinux.org> 10.0.4-alt1
- New version 10.0.4.

* Thu May 14 2026 Anton Midyukov <antohami@altlinux.org> 10.0.3-alt1
- New version 10.0.3.

* Thu Apr 16 2026 Anton Midyukov <antohami@altlinux.org> 10.0.1-alt1
- New version 10.0.1.

* Mon Mar 23 2026 Anton Midyukov <antohami@altlinux.org> 10.0.0-alt1
- New version 10.0.0.

* Thu Feb 05 2026 Polina Poidenko <polipoki@altlinux.org> 9.0.7-alt1
- new version (9.0.7) with rpmgs script

* Fri Oct 31 2025 Polina Poidenko <polipoki@altlinux.org> 9.0.6-alt1
- new version (9.0.6) with rpmgs script

* Mon Oct 06 2025 Polina Poidenko <polipoki@altlinux.org> 9.0.5-alt1
- new version (9.0.5)

* Mon Aug 25 2025 Anton Midyukov <antohami@altlinux.org> 9.0.4-alt1
- new version (9.0.4) with rpmgs script

* Sun Jan 12 2025 Anton Midyukov <antohami@altlinux.org> 8.0.8-alt1
- new version (8.0.8) with rpmgs script

* Tue Jan 07 2025 Anton Midyukov <antohami@altlinux.org> 8.0.7-alt1
- new version (8.0.7) with rpmgs script

* Thu Oct 17 2024 Anton Midyukov <antohami@altlinux.org> 8.0.6-alt1
- new version (8.0.6) with rpmgs script

* Tue Sep 10 2024 Anton Midyukov <antohami@altlinux.org> 8.0.5-alt1
- new version (8.0.5) with rpmgs script

* Fri Jul 19 2024 Anton Midyukov <antohami@altlinux.org> 8.0.4-alt1
- new version (8.0.4) with rpmgs script

* Tue Jun 04 2024 Anton Midyukov <antohami@altlinux.org> 8.0.3-alt1
- new version (8.0.3) with rpmgs script

* Mon Apr 29 2024 Anton Midyukov <antohami@altlinux.org> 8.0.2-alt1
- new version (8.0.2) with rpmgs script

* Sat Mar 16 2024 Anton Midyukov <antohami@altlinux.org> 8.0.1-alt1
- new version (8.0.1) with rpmgs script

* Sun Mar 03 2024 Anton Midyukov <antohami@altlinux.org> 8.0.0-alt1
- new version (8.0.0) with rpmgs script

* Fri Feb 23 2024 Anton Midyukov <antohami@altlinux.org> 7.0.11-alt1
- new version (7.0.11) with rpmgs script

* Fri Dec 29 2023 Anton Midyukov <antohami@altlinux.org> 7.0.10-alt1
- new version (7.0.10) with rpmgs script

* Fri Nov 10 2023 Anton Midyukov <antohami@altlinux.org> 7.0.9-alt1
- new version (7.0.9) with rpmgs script

* Mon Oct 02 2023 Anton Midyukov <antohami@altlinux.org> 7.0.8-alt1
- new version (7.0.8) with rpmgs script

* Mon Aug 14 2023 Anton Midyukov <antohami@altlinux.org> 7.0.7-alt1
- new version (7.0.7) with rpmgs script

* Fri Jul 07 2023 Anton Midyukov <antohami@altlinux.org> 7.0.6-alt1
- new version (7.0.6) with rpmgs script

* Sun May 28 2023 Anton Midyukov <antohami@altlinux.org> 7.0.5-alt1
- new version (7.0.5) with rpmgs script

* Fri Apr 14 2023 Anton Midyukov <antohami@altlinux.org> 7.0.2-alt1
- new version (7.0.2) with rpmgs script

* Sun Feb 12 2023 Anton Midyukov <antohami@altlinux.org> 7.0.0-alt1
- new version (7.0.0) with rpmgs script

* Sun Jan 15 2023 Anton Midyukov <antohami@altlinux.org> 6.0.10-alt1
- new version (6.0.10) with rpmgs script

* Sun Sep 11 2022 Anton Midyukov <antohami@altlinux.org> 6.0.7-alt1
- new version (6.0.7) with rpmgs script

* Wed Jun 22 2022 Anton Midyukov <antohami@altlinux.org> 6.0.6-alt1
- new version (6.0.6) with rpmgs script

* Sun May 08 2022 Anton Midyukov <antohami@altlinux.org> 6.0.5-alt1
- new version (6.0.5) with rpmgs script

* Wed Feb 23 2022 Anton Midyukov <antohami@altlinux.org> 6.0.2-alt1
- new version (6.0.2) with rpmgs script

* Tue Jan 04 2022 Anton Midyukov <antohami@altlinux.org> 6.0.0-alt1
- new version (6.0.0) with rpmgs script

* Sat Feb 13 2021 Anton Midyukov <antohami@altlinux.org> 5.1.9-alt1
- new version (5.1.9) with rpmgs script
- Update URL tag

* Fri Aug 16 2019 Anton Midyukov <antohami@altlinux.org> 5.1.4-alt1
- new version (5.1.4) with rpmgs script

* Fri Apr 26 2019 Anton Midyukov <antohami@altlinux.org> 5.1.2-alt1
- new version (5.1.2) with rpmgs script

* Sat Mar 16 2019 Anton Midyukov <antohami@altlinux.org> 5.1.0-alt1
- new version 5.1.0

* Thu Jan 03 2019 Anton Midyukov <antohami@altlinux.org> 5.0.2-alt1
- new version 5.0.2

* Sun Nov 18 2018 Anton Midyukov <antohami@altlinux.org> 5.0.1-alt1
- new version 5.0.1

* Wed Jul 18 2018 Anton Midyukov <antohami@altlinux.org> 5.0.0-alt1.rc3
- Initial build for ALT Sisyphus
