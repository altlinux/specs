
%define git_commit d93e4449b8b2ed334e70bd1eb629d3a4484851cb
%define git_rev 9242
%define sover 0.11

Name: mgba
Version: 0.11.0
Release: alt1

Summary: Game Boy Advance emulator
License: MPL-2.0
Group: Emulators

Url: https://%name.io/
Packager: Nazarov Denis <nenderus@altlinux.org>

ExcludeArch: %arm

# https://github.com/%name-emu/%name/archive/%version/%name-%version.tar.gz
Source: %name-%version.tar

BuildPreReq: libpostproc-devel
BuildPreReq: libzstd-devel

BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: libSDL2-devel
BuildRequires: libavfilter-devel
BuildRequires: libavformat-devel
BuildRequires: libedit-devel
BuildRequires: libelf-devel
BuildRequires: libepoxy-devel
BuildRequires: libfreetype-devel
BuildRequires: libjson-c-devel
BuildRequires: libminizip-devel
BuildRequires: libpng-devel
BuildRequires: libsqlite3-devel
BuildRequires: libswresample-devel
BuildRequires: libswscale-devel
BuildRequires: libzip-devel
BuildRequires: libzip-utils
BuildRequires: lua-devel
BuildRequires: qt5-multimedia-devel
BuildRequires: qt5-tools-devel

%description
mGBA is an emulator for running Game Boy Advance games. It aims to be faster and more accurate than many existing Game Boy Advance emulators, as well as adding features that other emulators lack. It also supports Game Boy and Game Boy Color games.

%package cli
Summary: Game Boy Advance emulator (CLI version)
Group: Emulators

%description cli
mGBA is an emulator for running Game Boy Advance games. It aims to be faster and more accurate than many existing Game Boy Advance emulators, as well as adding features that other emulators lack. It also supports Game Boy and Game Boy Color games.

This package provides SDL2-based CLI version of mGBA.

%package -n lib%name%sover
Summary: Shared library of mGBA
Group: System/Libraries

%description -n lib%name%sover
mGBA is an emulator for running Game Boy Advance games. It aims to be faster and more accurate than many existing Game Boy Advance emulators, as well as adding features that other emulators lack. It also supports Game Boy and Game Boy Color games.

This package provides shared library of mGBA.

%package -n lib%name-devel
Summary: Development files for library of mGBA
Group: Development/C

%description -n lib%name-devel
mGBA is an emulator for running Game Boy Advance games. It aims to be faster and more accurate than many existing Game Boy Advance emulators, as well as adding features that other emulators lack. It also supports Game Boy and Game Boy Color games.

This package provides development files for library of mGBA.

%prep
%setup

%build
# Generate version strings
sed -i -e 's/${GIT_COMMIT_SHORT}/%(c=%{git_commit}; echo ${c:0:8})/' src/core/version.c.in
sed -i -e 's/${GIT_COMMIT}/%git_commit/' src/core/version.c.in
sed -i -e 's/${GIT_BRANCH}/%version/' src/core/version.c.in
sed -i -e 's/${GIT_REV}/%git_rev/' src/core/version.c.in

%add_optflags -Wno-error=return-type
%cmake -Wno-dev
%cmake_build

%install
%cmake_install

%files
%_bindir/%name-qt
%_datadir/%name
%_iconsdir/hicolor/*/apps/io.mgba.mGBA.png
%_desktopdir/io.mgba.mGBA.desktop
%_defaultdocdir/mGBA
%_man6dir/%name-qt.6*

%files cli
%_bindir/%name
%_man6dir/%name.6*

%files  -n lib%name%sover
%_libdir/lib%name.so.*

%files -n lib%name-devel
%_includedir/%name
%_includedir/%name-util
%_libdir/lib%name.so

%changelog
* Thu Dec 24 2026 Nazarov Denis <nenderus@altlinux.org> 0.11.0-alt1
- New version 0.11.0.
- Enable JSON-C storage API and FreeType font rendering in scripts.
- Fix version strings generation (GIT_COMMIT_SHORT substitution order).

* Tue Mar 18 2025 Ivan A. Melnikov <iv@altlinux.org> 0.10.5-alt1.1
- NMU: build with recent gcc (fixes FTBFS on loongarch64)

* Tue Mar 11 2025 Nazarov Denis <nenderus@altlinux.org> 0.10.5-alt1
- New version 0.10.5.

* Mon Dec 09 2024 Nazarov Denis <nenderus@altlinux.org> 0.10.4-alt1
- New version 0.10.4.

* Thu Dec 05 2024 Nazarov Denis <nenderus@altlinux.org> 0.10.3-alt1.1
- Fix FTBFS

* Mon Jan 08 2024 Nazarov Denis <nenderus@altlinux.org> 0.10.3-alt1
- New version 0.10.3.

* Sun Sep 10 2023 Nazarov Denis <nenderus@altlinux.org> 0.10.2-alt2.1
- Fix FTBFS

* Sat Sep 02 2023 Nazarov Denis <nenderus@altlinux.org> 0.10.2-alt2
- Fix version strings

* Sat Sep 02 2023 Nazarov Denis <nenderus@altlinux.org> 0.10.2-alt1
- Initial build for ALT Linux
