Name: slapland
Version: 0.8
Release: alt1

Summary: A small arcade game about octopuses and falling ice blocks
License: GPL-3.0
Group: Games/Other
URL: https://github.com/dyadyabuzyaka/slapland
Vcs: https://github.com/dyadyabuzyaka/slapland.git

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-cmake
BuildRequires: cmake
BuildRequires: pkgconfig(Qt6Widgets)
BuildRequires: pkgconfig(Qt6Multimedia)
BuildRequires: pkgconfig(libavformat)
BuildRequires: pkgconfig(libavcodec)
BuildRequires: pkgconfig(libavutil)
BuildRequires: pkgconfig(libswresample)
BuildRequires: ffmpeg

%description
$description.

%prep
%setup

%build
%cmake
%cmake_build

%install
%cmake_install
rm -r %buildroot%_datadir/doc/%name

%files
%doc *.md CREDITS.txt SIL-OFL-1.1.txt
%_bindir/%name
%_datadir/%name
%_iconsdir/hicolor/256x256/apps/%name.png
%_datadir/applications/%name.desktop

%changelog
* Sun Nov 29 2026 Andrew A. Vasilyev <andy@altlinux.org> 0.8-alt1
- Initial build for ALT (Closes: #61708).
