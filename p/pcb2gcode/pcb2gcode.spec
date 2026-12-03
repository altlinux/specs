%def_with check
%define commit 581be45

Name: pcb2gcode
Version: 3.3.0
Release: alt1
Summary: Command-line software for the isolation, routing and drilling of PCBs
Group: Engineering
License: GPL-3.0-or-later
URL: https://github.com/pcb2gcode/pcb2gcode
VCS: https://github.com/pcb2gcode/pcb2gcode

Source: %name-%version.tar
Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake
BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: ccache
BuildRequires: boost-program_options-devel
BuildRequires: boost-geometry-devel
BuildRequires: libgeos-devel
BuildRequires: nlohmann-json-devel
BuildRequires: pkgconfig(libgerbv) >= 2.1.0
%if_with check
BuildRequires: ctest
BuildRequires: pkgconfig(glibmm-2.4) >= 2.8
BuildRequires: pkgconfig(gdkmm-3.0)
BuildRequires: pkgconfig(librsvg-2.0)
%endif

%description
pcb2gcode is a command-line software for the isolation, routing and drilling
of PCBs. It takes Gerber files as input and it outputs gcode files, suitable
for the milling of PCBs. It also includes an Autoleveller, useful
for the automatic dynamic calibration of the milling depth.

%prep
%setup
%patch -p1

# set upstream commit
sed -i 's/PCB2GCODE_GIT_VERSION "unknown"/PCB2GCODE_GIT_VERSION "%commit"/' \
	CMakeLists.txt

%build
%cmake \
	-DBUILD_TESTING=%{?_with_check:ON}%{!?_with_check:OFF}
%cmake_build

%install
%cmake_install

%check
%ctest

%files
%_bindir/*
%_man1dir/*.1.*
%doc AUTHORS README.md COPYING

%changelog
* Thu Dec 03 2026 Valery Zabrovsky <brow@altlinux.org> 3.3.0-alt1
- New version 3.3.0.

* Thu Oct 29 2026 Valery Zabrovsky <brow@altlinux.org> 3.1.0-alt1
- New version 3.1.0.
- Build with geos and ccache.
- Drop ExcludeArch.

* Thu Jul 23 2026 Valery Zabrovsky <brow@altlinux.org> 3.0.4-alt2
- Fix FTBFS with boost 1.91.0.

* Wed Apr 08 2026 Anton Midyukov <antohami@altlinux.org> 3.0.4-alt1
- New version 3.0.4.

* Sun Mar 15 2026 Anton Midyukov <antohami@altlinux.org> 3.0.3-alt1
- New version 3.0.3.
- Build with cmake.

* Mon Mar 09 2026 Anton Midyukov <antohami@altlinux.org> 3.0.2-alt1
- New version 3.0.2.

* Sun Mar 01 2026 Anton Midyukov <antohami@altlinux.org> 3.0.1-alt1
- New version 3.0.1.

* Fri Oct 07 2022 Anton Midyukov <antohami@altlinux.org> 2.5.0-alt1
- new version 2.5.0

* Sat Dec 11 2021 Anton Midyukov <antohami@altlinux.org> 2.4.0-alt3
- add -I%_includedir/librsvg-2.0 to CXXFLAGS (fix FTBFS)

* Sat Sep 25 2021 Anton Midyukov <antohami@altlinux.org> 2.4.0-alt2
- add compiler flag '-std=c++14' (fix build with gcc-c++ >= 11)
- ExcludeArch: %ix86 %arm (tests fails)

* Thu May 13 2021 Anton Midyukov <antohami@altlinux.org> 2.4.0-alt1
- new version 2.4.0

* Sun Jul 08 2018 Anton Midyukov <antohami@altlinux.org> 1.3.2-alt1.2
- Rebuilt for aarch64

* Thu May 31 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 1.3.2-alt1.1
- NMU: rebuilt with boost-1.67.0

* Tue Jul 25 2017 Anton Midyukov <antohami@altlinux.org> 1.3.2-alt1
- Initial build for ALT Sisyphus.
