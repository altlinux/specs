Name:           hexcurse
Version:        1.70.0
Release:        alt1
VCS:            https://github.com/prso/hexcurse-ng
Group:          File tools
License:        GPL-2.0
Summary:        A curses-based hex editing utility
Source:         %name-%version.tar.gz
Patch1:         0001-Adapt-help-for-80-columns.patch
Patch2:         0002-Document-CTRL-X-as-exit.patch


# Automatically added by buildreq on Tue Dec 08 2026
# optimized out: bash5 glibc-kernheaders-generic glibc-kernheaders-x86 gnu-config libgcc16-devel libgpg-error libtinfo-devel perl python3 python3-base sh5
BuildRequires: libncursesw-devel

%description
Hexcurse is a curses-based hex editing utility that can open, edit, and
save files and block devices, editing both the hexadecimal and decimal
values.

%prep
%setup
%autopatch -p1

%conf
%autoreconf
%configure

%build
%make_build

%install
%makeinstall_std

%files
%doc README.md
%_bindir/*
%_man1dir/*

%changelog
* Tue Dec 08 2026 Fr. Br. George <george@altlinux.ru> 1.70.0-alt1
- Initial build for ALT
