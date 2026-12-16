%define _unpackaged_files_terminate_build 1

Name: sc-im
Version: 0.8.5
Release: alt1

Summary: An ncurses spreadsheet program for terminal
License: BSD-4-Clause
Group: Office
Url: https://github.com/andmarti1424/sc-im
Vcs: https://github.com/andmarti1424/sc-im.git

Source: %name-%version.tar
Patch1: %name-%version-prefix.patch
Patch2: %name-%version-alt-scopen.patch
Patch3: %name-%version-cflags.patch

BuildRequires: bison
BuildRequires: gnuplot
BuildRequires: libncursesw-devel
BuildRequires: libxml2-devel
BuildRequires: libzip-devel
BuildRequires: libxlsxwriter-devel

Requires: gnuplot
Requires: xclip
Requires: xdg-utils

%description
Spreadsheet Calculator Improvised, aka sc-im, is an ncurses based,
vim-like spreadsheet calculator.

sc-im is based on sc, whose original authors are James Gosling and
Mark Weiser, and mods were later added by Chuck Martin.

%prep
%setup
%autopatch -p1

%build
CFLAGS="%optflags" %make_build -C src

%install
%makeinstall_std -C src

%files
%doc Readme.md LICENSE
%_bindir/%name
%_man1dir/%name.1.xz
%_datadir/%name/

%changelog
* Tue Dec 15 2026 Mikhail Nogin <joycap@altlinux.org> 0.8.5-alt1
- Initial build for ALT Sisyphus.
